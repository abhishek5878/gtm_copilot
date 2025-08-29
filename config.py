"""
Configuration file for GTM OS system

Contains all configurable parameters, API keys, and system settings.
"""

import os
from typing import Dict, List, Any


class GTMOSConfig:
    """Configuration class for GTM OS system"""
    
    # System settings
    SYSTEM_NAME = "GTM OS"
    VERSION = "1.0.0"
    DEBUG = os.getenv("GTM_OS_DEBUG", "false").lower() == "true"
    
    # API Keys (set via environment variables)
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
    REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID", "")
    REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET", "")
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")
    
    # Database settings
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///gtm_os.db")
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379")
    
    # Scoring weights (workspace-tunable)
    DEFAULT_SCORING_WEIGHTS = {
        "recency": 0.22,
        "source_trust": 0.20,
        "engagement_quality": 0.18,
        "icp_fit": 0.20,
        "cross_signal_boost": 0.20
    }
    
    # Source trust priors
    SOURCE_TRUST_PRIORS = {
        "reddit": {
            "niche": 0.85,  # r/SaaS, r/startups, r/salesops
            "generic": 0.65  # r/all, r/technology
        },
        "github": {
            "trending_repo": 0.80,
            "regular_repo": 0.60
        },
        "jobs": {
            "verified": 0.75,
            "aggregator": 0.55
        },
        "news": {
            "funding": 0.90,
            "product_launch": 0.80,
            "general": 0.60
        },
        "product_hunt": {
            "top_20": 0.80,
            "top_50": 0.70,
            "regular": 0.50
        }
    }
    
    # Tier thresholds
    TIER_THRESHOLDS = {
        "hot": 80,
        "warm": 60,
        "cold": 0
    }
    
    # Recency decay parameters
    RECENCY_HALF_LIFE_HOURS = 72  # 3 days default
    
    # Source mapping configuration
    SOURCE_MAPPING = {
        "reddit": {
            "subreddits": ["SaaS", "startups", "salesops", "revops", "growth"],
            "min_upvotes": 3,
            "min_comments": 2,
        },
        "github": {
            "min_stars_delta": 20,
            "topics": ["crm", "etl", "analytics", "automation"],
        },
        "jobs": {
            "titles": ["revops", "sales operations", "revenue operations"],
            "recency_days": 14,
        },
        "news": {
            "funding_threshold": 5000000,  # $5M
            "product_launch": True,
        },
        "product_hunt": {
            "launched_within_days": 7,
            "rank_top": 30,
        }
    }
    
    # Cadence configuration
    CADENCE = {
        "hot": "5min",
        "normal": "1h", 
        "cold": "6h"
    }
    
    # Simulation parameters
    SIMULATION_PARAMS = {
        "market": {
            "default_price_point": 100,
            "competitor_weight": 0.3,
        },
        "messaging": {
            "base_ctr": 2.0,
            "emotional_boost": 0.3,
        },
        "channel": {
            "default_budget": 1000,
            "default_timeframe_days": 30,
        },
        "pricing": {
            "default_cac": 100,
            "default_visitors": 1000,
        }
    }
    
    # Industry benchmarks
    INDUSTRY_BENCHMARKS = {
        "saas": {
            "avg_deal_size": 5000,
            "conversion_rate": 0.02,
            "churn_rate": 0.05,
        },
        "fintech": {
            "avg_deal_size": 8000,
            "conversion_rate": 0.015,
            "churn_rate": 0.04,
        },
        "ai": {
            "avg_deal_size": 12000,
            "conversion_rate": 0.01,
            "churn_rate": 0.03,
        }
    }
    
    # Channel performance benchmarks
    CHANNEL_BENCHMARKS = {
        "linkedin": {
            "cac": 50,
            "conversion_rate": 0.02,
            "reach_factor": 0.8,
        },
        "reddit": {
            "cac": 20,
            "conversion_rate": 0.01,
            "reach_factor": 2.0,
        },
        "product_hunt": {
            "cac": 30,
            "conversion_rate": 0.03,
            "reach_factor": 1.5,
        },
        "email": {
            "cac": 15,
            "conversion_rate": 0.05,
            "reach_factor": 3.0,
        },
        "twitter": {
            "cac": 25,
            "conversion_rate": 0.015,
            "reach_factor": 1.2,
        }
    }
    
    # ICP patterns
    ICP_PATTERNS = {
        "industries": ["saas", "fintech", "healthtech", "ecommerce", "ai", "cybersecurity"],
        "sizes": ["10-50", "50-200", "200+"],
        "roles": ["revops", "sales", "marketing", "engineering", "product", "operations"],
        "tech_stacks": ["python", "javascript", "react", "node", "aws", "gcp", "azure", "docker", "kubernetes"],
        "price_bands": ["freemium", "mid-market", "enterprise"]
    }
    
    # Success metrics
    SUCCESS_METRICS = {
        "leads": ["meetings", "signups", "paid", "cac", "time_to_first_lead"],
        "simulation": ["cac", "conversion_rate", "revenue", "roi", "break_even"],
        "mixed": ["lead_quality", "conversion_potential", "revenue_forecast"]
    }
    
    # Logging configuration
    LOGGING_CONFIG = {
        "level": "INFO",
        "format": "%(asctime)s - %(name)s - %(levelname)s - %(message)s",
        "file": "gtm_os.log"
    }
    
    # Rate limiting
    RATE_LIMITS = {
        "reddit": {"requests_per_minute": 60},
        "github": {"requests_per_hour": 5000},
        "news": {"requests_per_minute": 30},
        "product_hunt": {"requests_per_minute": 10},
    }
    
    # Feature flags
    FEATURE_FLAGS = {
        "enable_real_data_fetching": False,  # Set to True for production
        "enable_learning": True,
        "enable_experiments": True,
        "enable_crm_integration": False,
    }
    
    @classmethod
    def get_scoring_weights(cls, workspace_id: str = None) -> Dict[str, float]:
        """Get scoring weights for a workspace"""
        # In a real implementation, this would fetch from database
        return cls.DEFAULT_SCORING_WEIGHTS.copy()
    
    @classmethod
    def update_scoring_weights(cls, workspace_id: str, weights: Dict[str, float]):
        """Update scoring weights for a workspace"""
        # In a real implementation, this would save to database
        pass
    
    @classmethod
    def get_source_config(cls, source: str) -> Dict[str, Any]:
        """Get configuration for a specific source"""
        return cls.SOURCE_MAPPING.get(source, {})
    
    @classmethod
    def get_industry_benchmarks(cls, industry: str) -> Dict[str, float]:
        """Get benchmarks for a specific industry"""
        return cls.INDUSTRY_BENCHMARKS.get(industry, cls.INDUSTRY_BENCHMARKS["saas"])
    
    @classmethod
    def get_channel_benchmarks(cls, channel: str) -> Dict[str, float]:
        """Get benchmarks for a specific channel"""
        return cls.CHANNEL_BENCHMARKS.get(channel, {})
    
    @classmethod
    def is_feature_enabled(cls, feature: str) -> bool:
        """Check if a feature is enabled"""
        return cls.FEATURE_FLAGS.get(feature, False)
    
    @classmethod
    def validate_config(cls) -> List[str]:
        """Validate configuration and return any issues"""
        issues = []
        
        # Check required API keys
        if cls.FEATURE_FLAGS["enable_real_data_fetching"]:
            if not cls.OPENAI_API_KEY:
                issues.append("OPENAI_API_KEY is required for real data fetching")
            if not cls.REDDIT_CLIENT_ID or not cls.REDDIT_CLIENT_SECRET:
                issues.append("Reddit API credentials are required for Reddit data")
        
        # Validate scoring weights
        weights_sum = sum(cls.DEFAULT_SCORING_WEIGHTS.values())
        if abs(weights_sum - 1.0) > 0.01:
            issues.append(f"Scoring weights must sum to 1.0, got {weights_sum}")
        
        return issues


# Global config instance
config = GTMOSConfig()
