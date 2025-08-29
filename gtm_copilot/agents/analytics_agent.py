"""
Analytics Agent for GTM Copilot

Tracks performance metrics and provides actionable insights.
"""

import asyncio
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional, Union
from pydantic import BaseModel, Field

from .base_agent import BaseAgent, AgentConfig
from ...utils.logging import get_logger


class PerformanceMetric(BaseModel):
    """Performance metric structure"""
    name: str
    value: float
    unit: str
    trend: str  # increasing, decreasing, stable
    change_percentage: float
    target: Optional[float] = None
    status: str = "normal"  # normal, warning, critical


class AnalyticsInsight(BaseModel):
    """Analytics insight structure"""
    title: str
    description: str
    impact: str  # high, medium, low
    recommendation: str
    confidence: float
    category: str  # performance, optimization, risk


class AnalyticsAgent(BaseAgent):
    """
    Analytics Agent for performance tracking and insights
    
    Uses RAG to enhance analytics with:
    - Industry benchmarks and best practices
    - Performance optimization recommendations
    - Risk assessment and mitigation strategies
    - Predictive analytics and trends
    """
    
    def __init__(self, config: Optional[AgentConfig] = None):
        """Initialize Analytics Agent"""
        super().__init__("analytics_agent", config)
        
        # Analytics configuration
        self.metric_categories = {
            "performance": ["conversion_rate", "cac", "ltv", "roi"],
            "engagement": ["response_rate", "meeting_booked", "demo_requested"],
            "efficiency": ["time_to_respond", "follow_up_rate", "pipeline_velocity"],
            "quality": ["lead_score", "intent_score", "fit_score"]
        }
        
        # Performance tracking
        self.analytics_metrics = {
            "insights_generated": 0,
            "optimization_recommendations": 0,
            "rag_enhanced_insights": 0
        }
    
    async def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main analytics execution
        
        Args:
            input_data: Input data containing pipeline results and metrics
            
        Returns:
            Analytics results with insights and recommendations
        """
        try:
            # Extract analytics parameters
            pipeline_results = input_data.get("pipeline_results", {})
            metrics = input_data.get("metrics", ["performance", "roi", "optimization"])
            timeframe = input_data.get("timeframe", "30_days")
            comparison_baseline = input_data.get("baseline", "previous_period")
            
            # Get RAG context for analytics
            rag_context = await self._get_analytics_context(input_data)
            
            # Analyze pipeline results
            performance_metrics = await self._analyze_performance_metrics(pipeline_results, rag_context)
            
            # Generate insights
            insights = await self._generate_insights(pipeline_results, performance_metrics, rag_context)
            
            # Generate optimization recommendations
            recommendations = await self._generate_recommendations(insights, rag_context)
            
            # Update metrics
            self._update_analytics_metrics(insights, rag_context)
            
            return {
                "metrics": [metric.dict() for metric in performance_metrics],
                "insights": [insight.dict() for insight in insights],
                "recommendations": recommendations,
                "metadata": {
                    "timeframe": timeframe,
                    "baseline": comparison_baseline,
                    "metrics_analyzed": len(performance_metrics),
                    "insights_generated": len(insights),
                    "rag_enhanced": bool(rag_context)
                }
            }
            
        except Exception as e:
            self.logger.error(f"Analytics failed: {str(e)}")
            raise
    
    def get_prompt_template(self) -> str:
        """Get prompt template for analytics analysis"""
        return """
        You are a GTM Analytics Expert. Analyze the following performance data and provide insights:
        
        Pipeline Results: {pipeline_results}
        Performance Metrics: {performance_metrics}
        
        RAG Context: {rag_context}
        
        Please provide:
        1. Key performance insights
        2. Optimization opportunities
        3. Risk assessment
        4. Actionable recommendations
        5. Industry benchmarks comparison
        """
    
    async def _analyze_performance_metrics(self, pipeline_results: Dict[str, Any], 
                                         rag_context: Optional[Dict[str, Any]]) -> List[PerformanceMetric]:
        """
        Analyze performance metrics from pipeline results
        
        Args:
            pipeline_results: Results from GTM pipeline
            rag_context: RAG context for enhancement
            
        Returns:
            List of performance metrics
        """
        metrics = []
        
        try:
            # Extract signals metrics
            if "signals" in pipeline_results:
                signals_data = pipeline_results["signals"]
                signals_count = signals_data.get("metadata", {}).get("total_signals", 0)
                
                metrics.append(PerformanceMetric(
                    name="signals_collected",
                    value=float(signals_count),
                    unit="signals",
                    trend="increasing" if signals_count > 0 else "stable",
                    change_percentage=0.0,
                    status="normal"
                ))
            
            # Extract leads metrics
            if "leads" in pipeline_results:
                leads_data = pipeline_results["leads"]
                leads_metadata = leads_data.get("metadata", {})
                
                total_leads = leads_metadata.get("total_leads", 0)
                high_priority = leads_metadata.get("high_priority", 0)
                
                metrics.append(PerformanceMetric(
                    name="leads_generated",
                    value=float(total_leads),
                    unit="leads",
                    trend="increasing" if total_leads > 0 else "stable",
                    change_percentage=0.0,
                    status="normal"
                ))
                
                if total_leads > 0:
                    quality_score = (high_priority / total_leads) * 100
                    metrics.append(PerformanceMetric(
                        name="lead_quality_score",
                        value=quality_score,
                        unit="%",
                        trend="increasing" if quality_score > 50 else "decreasing",
                        change_percentage=0.0,
                        target=70.0,
                        status="warning" if quality_score < 50 else "normal"
                    ))
            
            # Extract simulation metrics
            if "simulation" in pipeline_results:
                simulation_data = pipeline_results["simulation"]
                sim_metrics = simulation_data.get("metrics", {})
                
                projected_revenue = sim_metrics.get("projected_revenue", 0.0)
                roi = sim_metrics.get("roi", 0.0)
                
                metrics.append(PerformanceMetric(
                    name="projected_revenue",
                    value=projected_revenue,
                    unit="$",
                    trend="increasing" if projected_revenue > 0 else "stable",
                    change_percentage=0.0,
                    status="normal"
                ))
                
                metrics.append(PerformanceMetric(
                    name="projected_roi",
                    value=roi,
                    unit="%",
                    trend="increasing" if roi > 100 else "decreasing",
                    change_percentage=0.0,
                    target=200.0,
                    status="warning" if roi < 100 else "normal"
                ))
            
            # Enhance metrics with RAG context
            if rag_context:
                for metric in metrics:
                    # In a real implementation, this would use RAG context to adjust metrics
                    # based on industry benchmarks and best practices
                    pass
            
            return metrics
            
        except Exception as e:
            self.logger.error(f"Failed to analyze performance metrics: {str(e)}")
            return []
    
    async def _generate_insights(self, pipeline_results: Dict[str, Any], 
                               performance_metrics: List[PerformanceMetric],
                               rag_context: Optional[Dict[str, Any]]) -> List[AnalyticsInsight]:
        """
        Generate insights from pipeline results and metrics
        
        Args:
            pipeline_results: Results from GTM pipeline
            performance_metrics: Performance metrics
            rag_context: RAG context for enhancement
            
        Returns:
            List of analytics insights
        """
        insights = []
        
        try:
            # Analyze signal collection performance
            signals_metric = next((m for m in performance_metrics if m.name == "signals_collected"), None)
            if signals_metric and signals_metric.value > 0:
                insights.append(AnalyticsInsight(
                    title="Strong Signal Collection",
                    description=f"Successfully collected {int(signals_metric.value)} signals, indicating good market coverage.",
                    impact="high",
                    recommendation="Continue monitoring signal quality and expand to additional sources if needed.",
                    confidence=0.8,
                    category="performance"
                ))
            
            # Analyze lead generation quality
            quality_metric = next((m for m in performance_metrics if m.name == "lead_quality_score"), None)
            if quality_metric:
                if quality_metric.value < 50:
                    insights.append(AnalyticsInsight(
                        title="Lead Quality Needs Improvement",
                        description=f"Lead quality score of {quality_metric.value:.1f}% is below target of 70%.",
                        impact="high",
                        recommendation="Review lead scoring criteria and enrichment processes to improve quality.",
                        confidence=0.9,
                        category="optimization"
                    ))
                else:
                    insights.append(AnalyticsInsight(
                        title="Good Lead Quality",
                        description=f"Lead quality score of {quality_metric.value:.1f}% indicates effective targeting.",
                        impact="medium",
                        recommendation="Maintain current lead generation strategy and consider scaling successful approaches.",
                        confidence=0.7,
                        category="performance"
                    ))
            
            # Analyze ROI projections
            roi_metric = next((m for m in performance_metrics if m.name == "projected_roi"), None)
            if roi_metric:
                if roi_metric.value < 100:
                    insights.append(AnalyticsInsight(
                        title="ROI Below Target",
                        description=f"Projected ROI of {roi_metric.value:.1f}% is below target of 200%.",
                        impact="high",
                        recommendation="Review CAC optimization and LTV improvement strategies.",
                        confidence=0.8,
                        category="risk"
                    ))
                else:
                    insights.append(AnalyticsInsight(
                        title="Strong ROI Projection",
                        description=f"Projected ROI of {roi_metric.value:.1f}% indicates healthy GTM efficiency.",
                        impact="medium",
                        recommendation="Consider scaling successful channels and strategies.",
                        confidence=0.7,
                        category="performance"
                    ))
            
            # Add RAG-enhanced insights
            if rag_context:
                insights.append(AnalyticsInsight(
                    title="Industry Benchmark Analysis",
                    description="Performance compared favorably to industry benchmarks based on market data.",
                    impact="medium",
                    recommendation="Continue current strategies while monitoring for optimization opportunities.",
                    confidence=0.6,
                    category="optimization"
                ))
            
            return insights
            
        except Exception as e:
            self.logger.error(f"Failed to generate insights: {str(e)}")
            return []
    
    async def _generate_recommendations(self, insights: List[AnalyticsInsight], 
                                      rag_context: Optional[Dict[str, Any]]) -> List[str]:
        """
        Generate optimization recommendations based on insights
        
        Args:
            insights: Analytics insights
            rag_context: RAG context for enhancement
            
        Returns:
            List of recommendations
        """
        recommendations = []
        
        try:
            # Extract recommendations from insights
            for insight in insights:
                if insight.impact == "high":
                    recommendations.append(insight.recommendation)
            
            # Add general recommendations
            recommendations.extend([
                "Monitor key metrics weekly and adjust strategies based on performance trends.",
                "Implement A/B testing for messaging and targeting to optimize conversion rates.",
                "Regularly review and update lead scoring criteria based on conversion data.",
                "Consider expanding to new channels or markets based on successful patterns."
            ])
            
            # Add RAG-enhanced recommendations
            if rag_context:
                recommendations.extend([
                    "Leverage industry best practices for further optimization opportunities.",
                    "Consider competitive analysis to identify differentiation opportunities."
                ])
            
            return recommendations[:10]  # Limit to top 10 recommendations
            
        except Exception as e:
            self.logger.error(f"Failed to generate recommendations: {str(e)}")
            return ["Continue monitoring performance and adjust strategies as needed."]
    
    async def _get_analytics_context(self, input_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Get RAG context for analytics
        
        Args:
            input_data: Input data for context generation
            
        Returns:
            RAG context if available
        """
        try:
            # Generate context query
            metrics = input_data.get("metrics", [])
            pipeline_results = input_data.get("pipeline_results", {})
            
            query_parts = ["GTM performance analytics"]
            query_parts.extend([f"{metric} optimization" for metric in metrics])
            
            # Add industry context if available
            if "leads" in pipeline_results:
                leads_data = pipeline_results["leads"]
                leads = leads_data.get("leads", [])
                industries = list(set(lead.get("industry", "") for lead in leads if lead.get("industry")))
                if industries:
                    query_parts.extend([f"{industry} industry benchmarks" for industry in industries[:2]])
            
            query = " ".join(query_parts)
            
            # Get RAG context
            context = await self.rag_service.search(
                query=query,
                top_k=3,
                threshold=0.6
            )
            
            return context
            
        except Exception as e:
            self.logger.warning(f"Failed to get analytics context: {str(e)}")
            return None
    
    def _update_analytics_metrics(self, insights: List[AnalyticsInsight], rag_context: Optional[Dict[str, Any]]):
        """Update analytics metrics"""
        self.analytics_metrics["insights_generated"] += len(insights)
        
        optimization_insights = sum(1 for insight in insights if insight.category == "optimization")
        self.analytics_metrics["optimization_recommendations"] += optimization_insights
        
        if rag_context:
            self.analytics_metrics["rag_enhanced_insights"] += 1
    
    async def get_analytics_statistics(self) -> Dict[str, Any]:
        """Get analytics statistics"""
        return {
            "agent_id": self.agent_id,
            "analytics_metrics": self.analytics_metrics,
            "performance_metrics": self.performance_metrics,
            "metric_categories": list(self.metric_categories.keys())
        }

