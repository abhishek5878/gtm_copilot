"""
Lead Scoring System for GTM OS

Implements the scoring algorithm with configurable weights and transparent attribution.
"""

import math
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Tuple

from src.models.data_contracts import (
    Engagement,
    ICP,
    LeadEvent,
    LeadCard,
    LeadTier,
    SourceType,
)


class LeadScoringEngine:
    """Lead scoring engine with configurable weights and algorithms"""
    
    def __init__(self, weights: Optional[Dict[str, float]] = None):
        """
        Initialize scoring engine with custom weights
        
        Args:
            weights: Custom weights for scoring components. Defaults to standard weights.
        """
        self.weights = weights or {
            "recency": 0.22,
            "source_trust": 0.20,
            "engagement_quality": 0.18,
            "icp_fit": 0.20,
            "cross_signal_boost": 0.20
        }
        
        # Source trust priors (workspace-tunable)
        self.source_trust_priors = {
            SourceType.REDDIT: {
                "niche": 0.85,  # r/SaaS, r/startups, r/salesops
                "generic": 0.65  # r/all, r/technology
            },
            SourceType.GITHUB: {
                "trending_repo": 0.80,
                "regular_repo": 0.60
            },
            SourceType.JOBS: {
                "verified": 0.75,
                "aggregator": 0.55
            },
            SourceType.NEWS: {
                "funding": 0.90,
                "product_launch": 0.80,
                "general": 0.60
            },
            SourceType.PRODUCT_HUNT: {
                "top_20": 0.80,
                "top_50": 0.70,
                "regular": 0.50
            }
        }
        
        # Tier thresholds
        self.tier_thresholds = {
            LeadTier.HOT: 80,
            LeadTier.WARM: 60,
            LeadTier.COLD: 0
        }
        
        # Recency decay parameters
        self.recency_half_life_hours = 72  # 3 days default
    
    def calculate_recency_factor(self, event: LeadEvent) -> float:
        """
        Calculate recency factor using exponential decay
        
        Args:
            event: Lead event with timestamp
            
        Returns:
            Recency factor between 0 and 1
        """
        now = datetime.utcnow()
        recency_hours = (now - event.timestamp).total_seconds() / 3600
        
        # Exponential decay: factor = exp(-recency_hours / half_life_hours)
        factor = math.exp(-recency_hours / self.recency_half_life_hours)
        return max(0.0, min(1.0, factor))
    
    def calculate_source_trust(self, event: LeadEvent) -> float:
        """
        Calculate source trust based on source type and context
        
        Args:
            event: Lead event
            
        Returns:
            Source trust score between 0 and 1
        """
        base_trust = self.source_trust_priors.get(event.source, {}).get("generic", 0.5)
        
        # Apply context-specific adjustments
        if event.source == SourceType.REDDIT:
            # Check if it's a niche subreddit
            niche_subs = ["saas", "startups", "salesops", "revops", "growth"]
            if any(sub in event.url.lower() for sub in niche_subs):
                base_trust = self.source_trust_priors[SourceType.REDDIT]["niche"]
        
        elif event.source == SourceType.GITHUB:
            # Check if it's a trending repository
            if event.engagement.stars_delta and event.engagement.stars_delta >= 20:
                base_trust = self.source_trust_priors[SourceType.GITHUB]["trending_repo"]
        
        elif event.source == SourceType.NEWS:
            # Check for funding or product launch signals
            if event.signal.value in ["funding_round", "product_launch"]:
                base_trust = self.source_trust_priors[SourceType.NEWS][event.signal.value]
        
        elif event.source == SourceType.PRODUCT_HUNT:
            # Check ranking (would need to be extracted from URL or metadata)
            # For now, use base trust
            pass
        
        return base_trust
    
    def calculate_engagement_quality(self, event: LeadEvent) -> float:
        """
        Calculate engagement quality based on source-specific metrics
        
        Args:
            event: Lead event
            
        Returns:
            Engagement quality score between 0 and 1
        """
        if event.source == SourceType.REDDIT:
            return self._calculate_reddit_engagement(event.engagement)
        elif event.source == SourceType.GITHUB:
            return self._calculate_github_engagement(event.engagement)
        elif event.source == SourceType.JOBS:
            return self._calculate_jobs_engagement(event.engagement)
        else:
            return 0.5  # Default for other sources
    
    def _calculate_reddit_engagement(self, engagement: Engagement) -> float:
        """Calculate Reddit-specific engagement quality"""
        upvotes = engagement.upvotes or 0
        comments = engagement.comments or 0
        author_karma = engagement.author_karma or 0
        
        # Normalize upvotes and comments using log scale
        upvote_score = math.log(upvotes + 1) * 0.6
        comment_score = math.log(comments + 1) * 0.4
        
        # Author credibility bonus
        author_bonus = min(1.0, author_karma / 1000) * 0.2
        
        # Combine scores and clamp to [0, 1]
        total_score = (upvote_score + comment_score) / 5 + author_bonus
        return max(0.0, min(1.0, total_score))
    
    def _calculate_github_engagement(self, engagement: Engagement) -> float:
        """Calculate GitHub-specific engagement quality"""
        stars_delta = engagement.stars_delta or 0
        contributors = engagement.contributors or 0
        
        # Normalize stars delta (assuming 20+ is significant)
        stars_score = min(1.0, stars_delta / 20) * 0.6
        
        # Normalize contributors (assuming 5+ is significant)
        contributors_score = min(1.0, contributors / 5) * 0.4
        
        return stars_score + contributors_score
    
    def _calculate_jobs_engagement(self, engagement: Engagement) -> float:
        """Calculate job board engagement quality"""
        job_count = engagement.job_count or 0
        
        # More job openings = higher engagement (hiring surge)
        return min(1.0, job_count / 10)  # 10+ jobs = max score
    
    def calculate_icp_fit(self, event: LeadEvent, target_icp: ICP) -> float:
        """
        Calculate ICP fit using cosine similarity
        
        Args:
            event: Lead event
            target_icp: Target ideal customer profile
            
        Returns:
            ICP fit score between 0 and 1
        """
        if not target_icp:
            return 0.5  # Neutral if no ICP defined
        
        # Extract company features
        company_features = self._extract_company_features(event)
        icp_features = self._extract_icp_features(target_icp)
        
        # Calculate cosine similarity
        similarity = self._cosine_similarity(company_features, icp_features)
        return max(0.0, min(1.0, similarity))
    
    def _extract_company_features(self, event: LeadEvent) -> Dict[str, float]:
        """Extract features from company event for ICP matching"""
        features = {}
        
        # Industry (would need NLP classification)
        # Size (from employee_count)
        if event.employee_count:
            if event.employee_count <= 50:
                features["size_small"] = 1.0
            elif event.employee_count <= 200:
                features["size_medium"] = 1.0
            else:
                features["size_large"] = 1.0
        
        # Tech stack
        if event.tech_stack:
            for tech in event.tech_stack:
                features[f"tech_{tech.lower()}"] = 1.0
        
        # Funding stage
        if event.funding_stage:
            features[f"funding_{event.funding_stage.lower()}"] = 1.0
        
        return features
    
    def _extract_icp_features(self, icp: ICP) -> Dict[str, float]:
        """Extract features from ICP definition"""
        features = {}
        
        # Industry
        if icp.industry:
            features[f"industry_{icp.industry.lower()}"] = 1.0
        
        # Size
        if icp.size:
            features[f"size_{icp.size.lower()}"] = 1.0
        
        # Tech stack
        if icp.tech:
            for tech in icp.tech:
                features[f"tech_{tech.lower()}"] = 1.0
        
        # Price band
        if icp.price_band:
            features[f"price_{icp.price_band.lower()}"] = 1.0
        
        return features
    
    def _cosine_similarity(self, vec1: Dict[str, float], vec2: Dict[str, float]) -> float:
        """Calculate cosine similarity between two feature vectors"""
        # Get all unique keys
        all_keys = set(vec1.keys()) | set(vec2.keys())
        
        if not all_keys:
            return 0.0
        
        # Calculate dot product and magnitudes
        dot_product = sum(vec1.get(key, 0) * vec2.get(key, 0) for key in all_keys)
        mag1 = math.sqrt(sum(vec1.get(key, 0) ** 2 for key in all_keys))
        mag2 = math.sqrt(sum(vec2.get(key, 0) ** 2 for key in all_keys))
        
        if mag1 == 0 or mag2 == 0:
            return 0.0
        
        return dot_product / (mag1 * mag2)
    
    def calculate_cross_signal_boost(self, events: List[LeadEvent]) -> float:
        """
        Calculate cross-signal boost for multiple sources within time window
        
        Args:
            events: List of events for the same company
            
        Returns:
            Cross-signal boost between 0 and 1
        """
        if len(events) <= 1:
            return 0.0
        
        # Check if events are within 14-day window
        now = datetime.utcnow()
        window_start = now - timedelta(days=14)
        
        recent_events = [e for e in events if e.timestamp >= window_start]
        
        if len(recent_events) == 2:
            return 0.2
        elif len(recent_events) >= 3:
            return 0.35
        else:
            return 0.0
    
    def score_lead(self, events: List[LeadEvent], target_icp: Optional[ICP] = None) -> LeadCard:
        """
        Score a lead based on multiple events and create a LeadCard
        
        Args:
            events: List of events for the same company
            target_icp: Target ideal customer profile
            
        Returns:
            LeadCard with score and attribution
        """
        if not events:
            raise ValueError("At least one event is required")
        
        # Use the most recent event as primary
        primary_event = max(events, key=lambda e: e.timestamp)
        
        # Calculate individual components
        recency_factor = self.calculate_recency_factor(primary_event)
        source_trust = self.calculate_source_trust(primary_event)
        engagement_quality = self.calculate_engagement_quality(primary_event)
        icp_fit = self.calculate_icp_fit(primary_event, target_icp)
        cross_signal_boost = self.calculate_cross_signal_boost(events)
        
        # Calculate weighted score
        score = 100 * (
            self.weights["recency"] * recency_factor +
            self.weights["source_trust"] * source_trust +
            self.weights["engagement_quality"] * engagement_quality +
            self.weights["icp_fit"] * icp_fit +
            self.weights["cross_signal_boost"] * cross_signal_boost
        )
        
        # Determine tier
        tier = self._determine_tier(score)
        
        # Generate attribution explanation
        why = self._generate_attribution_explanation(
            primary_event, events, score, recency_factor, 
            source_trust, engagement_quality, icp_fit, cross_signal_boost
        )
        
        # Create LeadCard
        return LeadCard(
            lead_id=f"{primary_event.company}_{primary_event.timestamp.strftime('%Y%m%d_%H%M%S')}",
            company=primary_event.company,
            domain=primary_event.domain,
            score=score,
            tier=tier,
            why=why,
            signals=[e.signal.value for e in events],
            raw_refs=[{"source": e.source.value, "url": e.url, "timestamp": e.timestamp} for e in events],
            icp_fit_score=icp_fit
        )
    
    def _determine_tier(self, score: float) -> LeadTier:
        """Determine lead tier based on score"""
        if score >= self.tier_thresholds[LeadTier.HOT]:
            return LeadTier.HOT
        elif score >= self.tier_thresholds[LeadTier.WARM]:
            return LeadTier.WARM
        else:
            return LeadTier.COLD
    
    def _generate_attribution_explanation(
        self, 
        primary_event: LeadEvent,
        events: List[LeadEvent],
        score: float,
        recency_factor: float,
        source_trust: float,
        engagement_quality: float,
        icp_fit: float,
        cross_signal_boost: float
    ) -> str:
        """Generate human-readable explanation of why lead surfaced"""
        explanations = []
        
        # Recency
        hours_ago = (datetime.utcnow() - primary_event.timestamp).total_seconds() / 3600
        if hours_ago < 24:
            explanations.append(f"{primary_event.source.value} activity ({int(hours_ago)}h ago)")
        else:
            days_ago = int(hours_ago / 24)
            explanations.append(f"{primary_event.source.value} activity ({days_ago}d ago)")
        
        # Engagement
        if primary_event.source == SourceType.REDDIT:
            if primary_event.engagement.upvotes and primary_event.engagement.upvotes >= 10:
                explanations.append(f"high engagement ({primary_event.engagement.upvotes} upvotes)")
        elif primary_event.source == SourceType.GITHUB:
            if primary_event.engagement.stars_delta and primary_event.engagement.stars_delta >= 20:
                explanations.append(f"trending repo (+{primary_event.engagement.stars_delta} stars)")
        
        # Cross-signal boost
        if cross_signal_boost > 0:
            source_count = len(set(e.source for e in events))
            explanations.append(f"activity across {source_count} sources")
        
        # ICP fit
        if icp_fit > 0.7:
            explanations.append("strong ICP match")
        elif icp_fit > 0.5:
            explanations.append("moderate ICP match")
        
        return f"Surfaced: {' + '.join(explanations)}."
    
    def update_weights(self, new_weights: Dict[str, float]) -> None:
        """Update scoring weights (for workspace customization)"""
        self.weights.update(new_weights)
    
    def update_source_trust(self, source: SourceType, context: str, new_trust: float) -> None:
        """Update source trust priors (for learning from feedback)"""
        if source not in self.source_trust_priors:
            self.source_trust_priors[source] = {}
        self.source_trust_priors[source][context] = new_trust
