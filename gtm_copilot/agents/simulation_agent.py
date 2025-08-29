"""
Simulation Agent for GTM Copilot

Runs GTM funnel simulations and ROI modeling with scenario analysis.
"""

import asyncio
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional, Union
from pydantic import BaseModel, Field

from .base_agent import BaseAgent, AgentConfig
from ...utils.logging import get_logger


class SimulationScenario(BaseModel):
    """Simulation scenario configuration"""
    name: str
    budget: float
    timeframe: str = "6_months"
    conversion_rate: float = 0.02
    cac: float = 500.0
    ltv: float = 5000.0
    assumptions: Dict[str, Any] = Field(default_factory=dict)


class SimulationResult(BaseModel):
    """Simulation result"""
    scenario_name: str
    projected_revenue: float
    roi: float
    cac: float
    ltv: float
    conversion_rate: float
    total_leads: int
    converted_leads: int
    risk_level: str = "medium"
    confidence: float = 0.8


class SimulationAgent(BaseAgent):
    """
    Simulation Agent for GTM funnel simulations
    
    Uses RAG to enhance simulations with:
    - Industry benchmarks and best practices
    - Market-specific conversion rates
    - Competitive analysis
    - Risk assessment
    """
    
    def __init__(self, config: Optional[AgentConfig] = None):
        """Initialize Simulation Agent"""
        super().__init__("simulation_agent", config)
        
        # Simulation configuration
        self.default_scenarios = {
            "market": {"budget": 10000, "focus": "market_expansion"},
            "icp": {"budget": 15000, "focus": "icp_refinement"},
            "messaging": {"budget": 8000, "focus": "messaging_optimization"},
            "pricing": {"budget": 12000, "focus": "pricing_strategy"},
            "pipeline": {"budget": 20000, "focus": "pipeline_optimization"}
        }
        
        # Performance tracking
        self.simulation_metrics = {
            "simulations_run": 0,
            "total_revenue_projected": 0.0,
            "avg_roi": 0.0,
            "rag_enhanced_simulations": 0
        }
    
    async def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main simulation execution
        
        Args:
            input_data: Input data containing simulation parameters
            
        Returns:
            Simulation results with metrics
        """
        try:
            # Extract simulation parameters
            leads = input_data.get("leads", [])
            scenarios = input_data.get("scenarios", ["market", "icp", "messaging", "pricing"])
            budget = input_data.get("budget", 10000)
            timeframe = input_data.get("timeframe", "6_months")
            assumptions = input_data.get("assumptions", {})
            
            # Get RAG context for simulation
            rag_context = await self._get_simulation_context(input_data)
            
            # Run simulations for each scenario
            simulation_results = {}
            total_metrics = {
                "projected_revenue": 0.0,
                "total_roi": 0.0,
                "total_cac": 0.0,
                "total_ltv": 0.0,
                "total_leads": len(leads),
                "converted_leads": 0
            }
            
            for scenario_name in scenarios:
                if scenario_name in self.default_scenarios:
                    scenario_config = self.default_scenarios[scenario_name].copy()
                    scenario_config["budget"] = budget * (scenario_config["budget"] / 10000)  # Scale budget
                    
                    result = await self._run_scenario_simulation(
                        scenario_name, scenario_config, leads, rag_context
                    )
                    simulation_results[scenario_name] = result
                    
                    # Aggregate metrics
                    total_metrics["projected_revenue"] += result.projected_revenue
                    total_metrics["total_roi"] += result.roi
                    total_metrics["total_cac"] += result.cac
                    total_metrics["total_ltv"] += result.ltv
                    total_metrics["converted_leads"] += result.converted_leads
            
            # Calculate averages
            num_scenarios = len(simulation_results)
            if num_scenarios > 0:
                avg_metrics = {
                    "projected_revenue": total_metrics["projected_revenue"] / num_scenarios,
                    "roi": total_metrics["total_roi"] / num_scenarios,
                    "cac": total_metrics["total_cac"] / num_scenarios,
                    "ltv": total_metrics["total_ltv"] / num_scenarios
                }
            else:
                avg_metrics = {"projected_revenue": 0.0, "roi": 0.0, "cac": 0.0, "ltv": 0.0}
            
            # Update metrics
            self._update_simulation_metrics(simulation_results, rag_context)
            
            return {
                "scenarios": {name: result.dict() for name, result in simulation_results.items()},
                "metrics": avg_metrics,
                "total_metrics": total_metrics,
                "metadata": {
                    "scenarios_run": len(simulation_results),
                    "total_budget": budget,
                    "timeframe": timeframe,
                    "rag_enhanced": bool(rag_context),
                    "assumptions": assumptions
                }
            }
            
        except Exception as e:
            self.logger.error(f"Simulation failed: {str(e)}")
            raise
    
    def get_prompt_template(self) -> str:
        """Get prompt template for simulation analysis"""
        return """
        You are a GTM Simulation Expert. Analyze the following scenario and provide insights:
        
        Scenario: {scenario_name}
        Budget: ${budget:,.0f}
        Leads: {num_leads}
        Focus: {focus}
        
        RAG Context: {rag_context}
        
        Please provide:
        1. Projected revenue estimate
        2. Expected ROI percentage
        3. Recommended CAC and LTV targets
        4. Conversion rate expectations
        5. Risk assessment and recommendations
        """
    
    async def _run_scenario_simulation(self, scenario_name: str, scenario_config: Dict[str, Any], 
                                     leads: List[Dict[str, Any]], rag_context: Optional[Dict[str, Any]]) -> SimulationResult:
        """
        Run simulation for a specific scenario
        
        Args:
            scenario_name: Name of the scenario
            scenario_config: Scenario configuration
            leads: List of leads to simulate
            rag_context: RAG context for enhancement
            
        Returns:
            Simulation result
        """
        try:
            budget = scenario_config["budget"]
            focus = scenario_config["focus"]
            num_leads = len(leads)
            
            # Get RAG-enhanced parameters
            enhanced_params = await self._get_enhanced_parameters(scenario_name, focus, rag_context)
            
            # Calculate simulation metrics
            conversion_rate = enhanced_params.get("conversion_rate", 0.02)
            cac = enhanced_params.get("cac", 500.0)
            ltv = enhanced_params.get("ltv", 5000.0)
            
            # Calculate projections
            converted_leads = int(num_leads * conversion_rate)
            projected_revenue = converted_leads * ltv
            total_cost = num_leads * cac
            roi = ((projected_revenue - total_cost) / total_cost) * 100 if total_cost > 0 else 0
            
            # Determine risk level
            risk_level = self._assess_risk(roi, conversion_rate, budget)
            
            # Calculate confidence based on RAG context
            confidence = 0.8 if rag_context else 0.6
            
            result = SimulationResult(
                scenario_name=scenario_name,
                projected_revenue=projected_revenue,
                roi=roi,
                cac=cac,
                ltv=ltv,
                conversion_rate=conversion_rate,
                total_leads=num_leads,
                converted_leads=converted_leads,
                risk_level=risk_level,
                confidence=confidence
            )
            
            return result
            
        except Exception as e:
            self.logger.error(f"Failed to run scenario {scenario_name}: {str(e)}")
            # Return default result
            return SimulationResult(
                scenario_name=scenario_name,
                projected_revenue=0.0,
                roi=0.0,
                cac=500.0,
                ltv=5000.0,
                conversion_rate=0.02,
                total_leads=len(leads),
                converted_leads=0,
                risk_level="high",
                confidence=0.5
            )
    
    async def _get_enhanced_parameters(self, scenario_name: str, focus: str, 
                                     rag_context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Get RAG-enhanced simulation parameters
        
        Args:
            scenario_name: Scenario name
            focus: Focus area
            rag_context: RAG context
            
        Returns:
            Enhanced parameters
        """
        # Default parameters
        params = {
            "conversion_rate": 0.02,
            "cac": 500.0,
            "ltv": 5000.0
        }
        
        # Enhance with RAG context if available
        if rag_context:
            # In a real implementation, this would analyze RAG context
            # and adjust parameters based on industry benchmarks
            params["conversion_rate"] = 0.025  # Slightly higher with context
            params["cac"] = 450.0  # Slightly lower with optimization
            params["ltv"] = 5500.0  # Slightly higher with better targeting
        
        # Adjust based on scenario focus
        if focus == "market_expansion":
            params["cac"] *= 1.2  # Higher CAC for new markets
            params["conversion_rate"] *= 0.8  # Lower conversion for new markets
        elif focus == "icp_refinement":
            params["conversion_rate"] *= 1.3  # Higher conversion with better ICP
            params["cac"] *= 0.9  # Lower CAC with better targeting
        elif focus == "messaging_optimization":
            params["conversion_rate"] *= 1.2  # Higher conversion with better messaging
        elif focus == "pricing_strategy":
            params["ltv"] *= 1.1  # Higher LTV with better pricing
        elif focus == "pipeline_optimization":
            params["conversion_rate"] *= 1.15  # Higher conversion with better pipeline
            params["cac"] *= 0.95  # Lower CAC with optimization
        
        return params
    
    def _assess_risk(self, roi: float, conversion_rate: float, budget: float) -> str:
        """Assess risk level based on simulation metrics"""
        if roi < 0:
            return "high"
        elif roi < 100:
            return "medium"
        elif roi < 300:
            return "low"
        else:
            return "very_low"
    
    async def _get_simulation_context(self, input_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Get RAG context for simulation
        
        Args:
            input_data: Input data for context generation
            
        Returns:
            RAG context if available
        """
        try:
            # Generate context query
            scenarios = input_data.get("scenarios", [])
            budget = input_data.get("budget", 10000)
            
            query_parts = []
            for scenario in scenarios:
                query_parts.append(f"{scenario} GTM strategy")
            
            query_parts.append(f"budget ${budget:,.0f}")
            query_parts.append("ROI benchmarks conversion rates")
            
            query = " ".join(query_parts)
            
            # Get RAG context
            context = await self.rag_service.search(
                query=query,
                top_k=3,
                threshold=0.6
            )
            
            return context
            
        except Exception as e:
            self.logger.warning(f"Failed to get simulation context: {str(e)}")
            return None
    
    def _update_simulation_metrics(self, results: Dict[str, SimulationResult], rag_context: Optional[Dict[str, Any]]):
        """Update simulation metrics"""
        self.simulation_metrics["simulations_run"] += len(results)
        
        total_revenue = sum(result.projected_revenue for result in results.values())
        self.simulation_metrics["total_revenue_projected"] += total_revenue
        
        avg_roi = sum(result.roi for result in results.values()) / len(results) if results else 0
        self.simulation_metrics["avg_roi"] = avg_roi
        
        if rag_context:
            self.simulation_metrics["rag_enhanced_simulations"] += 1
    
    async def get_simulation_statistics(self) -> Dict[str, Any]:
        """Get simulation statistics"""
        return {
            "agent_id": self.agent_id,
            "simulation_metrics": self.simulation_metrics,
            "performance_metrics": self.performance_metrics,
            "default_scenarios": list(self.default_scenarios.keys())
        }

