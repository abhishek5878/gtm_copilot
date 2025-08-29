"""
Orchestrator Agent for GTM OS

Routes user requests to appropriate agents, ensures minimal fetching, deduplication,
and provenance tracking. Learns from feedback to adjust weights and improve performance.
"""

import uuid
from datetime import datetime
from typing import Dict, List, Optional, Union

from src.agents.intent_parser import IntentParserAgent
from src.agents.simulation_agent import SimulationAgent
from src.models.data_contracts import (
    Intent,
    LeadCard,
    LeadEvent,
    SimulationOutput,
    SimulationRequest,
    SimulationScenario,
    SourcePlan,
    SourceType,
)
from src.scoring.lead_scoring import LeadScoringEngine


class OrchestratorAgent:
    """Main orchestrator that coordinates all agents in the GTM OS system"""
    
    def __init__(self):
        """Initialize orchestrator with all required agents"""
        self.intent_parser = IntentParserAgent()
        self.simulation_agent = SimulationAgent()
        self.scoring_engine = LeadScoringEngine()
        
        # Source mapping configuration
        self.source_mapping = {
            SourceType.REDDIT: {
                "subreddits": ["SaaS", "startups", "salesops", "revops", "growth"],
                "min_upvotes": 3,
                "min_comments": 2,
            },
            SourceType.GITHUB: {
                "min_stars_delta": 20,
                "topics": ["crm", "etl", "analytics", "automation"],
            },
            SourceType.JOBS: {
                "titles": ["revops", "sales operations", "revenue operations"],
                "recency_days": 14,
            },
            SourceType.NEWS: {
                "funding_threshold": 5000000,  # $5M
                "product_launch": True,
            },
            SourceType.PRODUCT_HUNT: {
                "launched_within_days": 7,
                "rank_top": 30,
            }
        }
        
        # Cadence configuration
        self.cadence = {
            "hot": "5min",
            "normal": "1h", 
            "cold": "6h"
        }
        
        # Learning and feedback tracking
        self.feedback_history = []
        self.performance_metrics = {}
    
    def process_request(self, user_query: str) -> Dict:
        """
        Process user request and return appropriate response
        
        Args:
            user_query: Natural language query from user
            
        Returns:
            Dictionary with response data and metadata
        """
        request_id = str(uuid.uuid4())
        start_time = datetime.utcnow()
        
        try:
            # Step 1: Parse intent
            intent = self.intent_parser.parse_intent(user_query)
            intent = self.intent_parser.enhance_intent(intent)
            
            # Validate intent
            validation_issues = self.intent_parser.validate_intent(intent)
            if validation_issues:
                return {
                    "request_id": request_id,
                    "status": "validation_error",
                    "issues": validation_issues,
                    "timestamp": start_time
                }
            
            # Step 2: Route based on task type
            if intent.task_type.value == "leads":
                return self._handle_lead_request(intent, request_id, start_time)
            elif intent.task_type.value == "simulation":
                return self._handle_simulation_request(intent, request_id, start_time)
            elif intent.task_type.value == "mixed":
                return self._handle_mixed_request(intent, request_id, start_time)
            else:
                return {
                    "request_id": request_id,
                    "status": "error",
                    "message": f"Unknown task type: {intent.task_type}",
                    "timestamp": start_time
                }
                
        except Exception as e:
            return {
                "request_id": request_id,
                "status": "error",
                "message": str(e),
                "timestamp": start_time
            }
    
    def _handle_lead_request(self, intent: Intent, request_id: str, start_time: datetime) -> Dict:
        """Handle lead discovery requests"""
        # Create source plan
        source_plan = self._create_source_plan(intent)
        
        # Simulate lead events (in real implementation, this would fetch from sources)
        lead_events = self._simulate_lead_events(intent, source_plan)
        
        # Score and create lead cards
        lead_cards = self._create_lead_cards(lead_events, intent.icp)
        
        # Track performance
        self._track_request_performance(request_id, "leads", len(lead_cards), start_time)
        
        return {
            "request_id": request_id,
            "status": "success",
            "task_type": "leads",
            "source_plan": source_plan.dict(),
            "lead_cards": [card.dict() for card in lead_cards],
            "summary": {
                "total_leads": len(lead_cards),
                "hot_leads": len([c for c in lead_cards if c.tier.value == "hot"]),
                "warm_leads": len([c for c in lead_cards if c.tier.value == "warm"]),
                "cold_leads": len([c for c in lead_cards if c.tier.value == "cold"]),
            },
            "timestamp": start_time
        }
    
    def _handle_simulation_request(self, intent: Intent, request_id: str, start_time: datetime) -> Dict:
        """Handle simulation requests"""
        # Determine simulation scenario based on intent
        scenario = self._determine_simulation_scenario(intent)
        
        # Create simulation request
        sim_request = SimulationRequest(
            scenario=scenario,
            inputs=self._extract_simulation_inputs(intent),
            constraints=intent.constraints,
            timeframe=intent.timeframe
        )
        
        # Run simulation
        simulation_output = self.simulation_agent.run_simulation(sim_request)
        
        # Track performance
        self._track_request_performance(request_id, "simulation", 1, start_time)
        
        return {
            "request_id": request_id,
            "status": "success",
            "task_type": "simulation",
            "scenario": scenario.value,
            "simulation_output": simulation_output.dict(),
            "timestamp": start_time
        }
    
    def _handle_mixed_request(self, intent: Intent, request_id: str, start_time: datetime) -> Dict:
        """Handle mixed requests (leads + simulation)"""
        # Get leads first
        lead_response = self._handle_lead_request(intent, request_id, start_time)
        
        # Create simulation based on lead insights
        simulation_intent = self._create_simulation_from_leads(intent, lead_response.get("lead_cards", []))
        sim_response = self._handle_simulation_request(simulation_intent, request_id, start_time)
        
        return {
            "request_id": request_id,
            "status": "success",
            "task_type": "mixed",
            "leads": lead_response,
            "simulation": sim_response,
            "timestamp": start_time
        }
    
    def _create_source_plan(self, intent: Intent) -> SourcePlan:
        """Create source plan based on intent"""
        plan_id = str(uuid.uuid4())
        
        sources = []
        for source_type in intent.sources:
            if source_type in self.source_mapping:
                source_config = self.source_mapping[source_type].copy()
                sources.append({
                    "name": source_type.value,
                    "filters": source_config
                })
        
        return SourcePlan(
            plan_id=plan_id,
            sources=sources,
            cadence=self.cadence
        )
    
    def _simulate_lead_events(self, intent: Intent, source_plan: SourcePlan) -> List[LeadEvent]:
        """Simulate lead events (placeholder for real data fetching)"""
        # This is a placeholder - in real implementation, this would fetch from actual sources
        events = []
        
        # Simulate some sample events based on intent
        sample_companies = [
            "Acme Analytics", "DataFlow Inc", "MetricsMaster", "RevOps Pro", "SalesIntel"
        ]
        
        for i, company in enumerate(sample_companies):
            if intent.icp and intent.icp.industry:
                # Only include companies that match ICP
                if intent.icp.industry in company.lower():
                    event = LeadEvent(
                        company=company,
                        domain=f"{company.lower().replace(' ', '')}.com",
                        source=SourceType.REDDIT,
                        signal="hiring_surge",
                        timestamp=datetime.utcnow(),
                        engagement={
                            "upvotes": 15 + i * 5,
                            "comments": 7 + i * 2,
                            "author_karma": 200 + i * 50
                        },
                        snippet=f"{company} is hiring for RevOps roles...",
                        url=f"https://reddit.com/r/salesops/comments/{i}",
                        author=f"user{i}",
                        location="US",
                        tech_stack=["python", "sql", "salesforce"],
                        funding_stage="series_a",
                        employee_count=50 + i * 25
                    )
                    events.append(event)
        
        return events
    
    def _create_lead_cards(self, events: List[LeadEvent], icp: Optional[Dict]) -> List[LeadCard]:
        """Create lead cards from events"""
        # Group events by company
        company_events = {}
        for event in events:
            if event.company not in company_events:
                company_events[event.company] = []
            company_events[event.company].append(event)
        
        # Score each company's events
        lead_cards = []
        for company, company_events_list in company_events.items():
            card = self.scoring_engine.score_lead(company_events_list, icp)
            lead_cards.append(card)
        
        # Sort by score (highest first)
        lead_cards.sort(key=lambda x: x.score, reverse=True)
        
        return lead_cards
    
    def _determine_simulation_scenario(self, intent: Intent) -> SimulationScenario:
        """Determine simulation scenario based on intent"""
        # Analyze intent to determine scenario
        if "messaging" in intent.success_metrics or "headline" in str(intent.constraints):
            return SimulationScenario.MESSAGING
        elif "channel" in intent.success_metrics or "budget" in intent.constraints:
            return SimulationScenario.CHANNEL
        elif "pricing" in intent.success_metrics:
            return SimulationScenario.PRICING
        elif "pipeline" in intent.success_metrics:
            return SimulationScenario.PIPELINE
        elif "market" in intent.success_metrics:
            return SimulationScenario.MARKET
        else:
            return SimulationScenario.COMBINED
    
    def _extract_simulation_inputs(self, intent: Intent) -> Dict:
        """Extract simulation inputs from intent"""
        inputs = {}
        
        # Extract ICP information
        if intent.icp:
            inputs["icp"] = intent.icp.dict()
        
        # Extract budget information
        if "budget" in intent.constraints:
            inputs["budget"] = intent.constraints["budget"]
        
        # Extract timeframe
        if intent.timeframe:
            inputs["timeframe_days"] = (
                intent.timeframe.get("to", datetime.utcnow()) - 
                intent.timeframe.get("from", datetime.utcnow())
            ).days
        
        return inputs
    
    def _create_simulation_from_leads(self, intent: Intent, lead_cards: List[Dict]) -> Intent:
        """Create simulation intent based on lead insights"""
        # Analyze lead cards to create simulation parameters
        avg_score = sum(card["score"] for card in lead_cards) / len(lead_cards) if lead_cards else 0
        
        simulation_intent = Intent(
            task_type="simulation",
            timeframe=intent.timeframe,
            icp=intent.icp,
            sources=intent.sources,
            constraints={
                **intent.constraints,
                "lead_quality": avg_score,
                "lead_volume": len(lead_cards)
            },
            success_metrics=["cac", "conversion_rate", "revenue"]
        )
        
        return simulation_intent
    
    def _track_request_performance(self, request_id: str, task_type: str, result_count: int, start_time: datetime):
        """Track request performance for learning"""
        end_time = datetime.utcnow()
        duration = (end_time - start_time).total_seconds()
        
        self.performance_metrics[request_id] = {
            "task_type": task_type,
            "result_count": result_count,
            "duration_seconds": duration,
            "timestamp": start_time
        }
    
    def record_feedback(self, request_id: str, feedback_type: str, feedback_data: Dict):
        """
        Record user feedback for learning and improvement
        
        Args:
            request_id: ID of the original request
            feedback_type: Type of feedback (accept, reject, snooze, etc.)
            feedback_data: Additional feedback data
        """
        feedback = {
            "request_id": request_id,
            "feedback_type": feedback_type,
            "feedback_data": feedback_data,
            "timestamp": datetime.utcnow()
        }
        
        self.feedback_history.append(feedback)
        
        # Update scoring weights based on feedback
        self._update_weights_from_feedback(feedback)
    
    def _update_weights_from_feedback(self, feedback: Dict):
        """Update scoring weights based on user feedback"""
        # Simple weight adjustment based on feedback
        if feedback["feedback_type"] == "accept":
            # Increase weights for sources that generated accepted leads
            pass
        elif feedback["feedback_type"] == "reject":
            # Decrease weights for sources that generated rejected leads
            pass
        
        # In a real implementation, this would use more sophisticated learning algorithms
    
    def get_performance_summary(self) -> Dict:
        """Get performance summary for monitoring"""
        if not self.performance_metrics:
            return {"message": "No performance data available"}
        
        total_requests = len(self.performance_metrics)
        avg_duration = sum(m["duration_seconds"] for m in self.performance_metrics.values()) / total_requests
        
        task_type_counts = {}
        for metric in self.performance_metrics.values():
            task_type = metric["task_type"]
            task_type_counts[task_type] = task_type_counts.get(task_type, 0) + 1
        
        return {
            "total_requests": total_requests,
            "average_duration_seconds": avg_duration,
            "task_type_distribution": task_type_counts,
            "feedback_count": len(self.feedback_history)
        }
