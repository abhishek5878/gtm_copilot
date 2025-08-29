"""
Intent Analyzer Service for GTM Copilot

Analyzes buyer intent from various signals and activities.
"""

import asyncio
from typing import Any, Dict, List, Optional

from ...utils.config import get_config
from ...utils.logging import get_logger


class IntentAnalyzer:
    """Intent analyzer service"""
    
    def __init__(self):
        """Initialize intent analyzer"""
        self.logger = get_logger("intent_analyzer")
        self.config = get_config()
    
    async def analyze_intent(self, signal_data: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Analyze intent from signal data
        
        Args:
            signal_data: List of signals to analyze
            
        Returns:
            Intent analysis result
        """
        try:
            self.logger.info(f"Analyzing intent from {len(signal_data)} signals")
            
            # Analyze intent from signals
            intent_signals = []
            total_score = 0.0
            
            for signal in signal_data:
                intent_signal = self._analyze_single_signal(signal)
                intent_signals.append(intent_signal)
                total_score += intent_signal.get("score", 0.0)
            
            # Calculate average score
            avg_score = total_score / len(intent_signals) if intent_signals else 0.0
            
            # Generate summary
            summary = self._generate_intent_summary(intent_signals, avg_score)
            
            result = {
                "signals": intent_signals,
                "score": avg_score,
                "summary": summary,
                "intent_level": self._get_intent_level(avg_score),
                "confidence": min(0.95, avg_score + 0.1)
            }
            
            self.logger.info(f"Intent analysis completed. Score: {avg_score:.2f}")
            return result
            
        except Exception as e:
            self.logger.error(f"Failed to analyze intent: {str(e)}")
            return {
                "signals": [],
                "score": 0.0,
                "summary": "Intent analysis failed",
                "intent_level": "unknown",
                "confidence": 0.0
            }
    
    def _analyze_single_signal(self, signal: Dict[str, Any]) -> Dict[str, Any]:
        """Analyze intent from a single signal"""
        
        content = signal.get("content", "").lower()
        signal_type = signal.get("type", "").lower()
        
        # Define intent keywords and their weights
        intent_keywords = {
            "hiring": ["hiring", "job", "position", "recruiting", "team", "developer", "engineer"],
            "funding": ["funding", "raise", "investment", "series", "venture", "capital"],
            "product_launch": ["launch", "release", "new product", "feature", "announcement"],
            "expansion": ["expand", "growth", "new market", "international", "scaling"],
            "partnership": ["partnership", "collaboration", "integration", "alliance"],
            "acquisition": ["acquire", "acquisition", "merger", "buyout"],
            "technology": ["ai", "machine learning", "automation", "innovation", "tech"]
        }
        
        # Calculate intent score
        score = 0.0
        detected_intents = []
        
        for intent_type, keywords in intent_keywords.items():
            keyword_matches = sum(1 for keyword in keywords if keyword in content)
            if keyword_matches > 0:
                intent_score = min(1.0, keyword_matches * 0.2)
                score += intent_score
                detected_intents.append({
                    "type": intent_type,
                    "score": intent_score,
                    "keywords": [k for k in keywords if k in content]
                })
        
        # Boost score based on signal type
        type_boost = {
            "hiring": 0.3,
            "funding": 0.4,
            "product_launch": 0.3,
            "announcement": 0.2,
            "discussion": 0.1
        }
        
        if signal_type in type_boost:
            score += type_boost[signal_type]
        
        # Normalize score
        score = min(1.0, score)
        
        return {
            "signal_id": signal.get("id", ""),
            "content": signal.get("content", ""),
            "intent_score": score,
            "detected_intents": detected_intents,
            "signal_type": signal_type,
            "confidence": min(0.95, score + 0.1)
        }
    
    def _generate_intent_summary(self, intent_signals: List[Dict[str, Any]], avg_score: float) -> str:
        """Generate intent summary"""
        
        if not intent_signals:
            return "No intent signals detected"
        
        # Count intent types
        intent_counts = {}
        for signal in intent_signals:
            for intent in signal.get("detected_intents", []):
                intent_type = intent["type"]
                intent_counts[intent_type] = intent_counts.get(intent_type, 0) + 1
        
        # Generate summary
        if intent_counts:
            top_intents = sorted(intent_counts.items(), key=lambda x: x[1], reverse=True)[:3]
            intent_list = [f"{intent} ({count})" for intent, count in top_intents]
            summary = f"Detected {len(intent_signals)} intent signals with average score {avg_score:.2f}. Top intents: {', '.join(intent_list)}"
        else:
            summary = f"Analyzed {len(intent_signals)} signals with average intent score {avg_score:.2f}"
        
        return summary
    
    def _get_intent_level(self, score: float) -> str:
        """Get intent level based on score"""
        if score >= 0.8:
            return "high"
        elif score >= 0.5:
            return "medium"
        elif score >= 0.2:
            return "low"
        else:
            return "none"

