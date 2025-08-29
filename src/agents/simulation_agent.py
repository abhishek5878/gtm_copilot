"""
Simulation Agent for GTM OS

Provides GTM sandbox functionality to forecast outcomes for various go-to-market choices
before spending money or time. Includes 6 sub-modules for different simulation types.
"""

import math
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Union

from src.models.data_contracts import (
    ICP,
    Projection,
    SimulationOutput,
    SimulationRequest,
    SimulationScenario,
)


class SimulationAgent:
    """Main simulation agent that orchestrates different simulation types"""
    
    def __init__(self):
        """Initialize simulation agent with all sub-modules"""
        self.market_simulator = MarketSimulator()
        self.icp_simulator = ICPSimulator()
        self.messaging_simulator = MessagingSimulator()
        self.channel_simulator = ChannelMixSimulator()
        self.pricing_simulator = PricingSimulator()
        self.pipeline_simulator = PipelineSimulator()
    
    def run_simulation(self, request: SimulationRequest) -> SimulationOutput:
        """
        Run simulation based on request type
        
        Args:
            request: Simulation request with scenario and inputs
            
        Returns:
            Simulation output with projections and recommendations
        """
        if request.scenario == SimulationScenario.MARKET:
            return self.market_simulator.simulate(request.inputs, request.constraints)
        elif request.scenario == SimulationScenario.ICP:
            return self.icp_simulator.simulate(request.inputs, request.constraints)
        elif request.scenario == SimulationScenario.MESSAGING:
            return self.messaging_simulator.simulate(request.inputs, request.constraints)
        elif request.scenario == SimulationScenario.CHANNEL:
            return self.channel_simulator.simulate(request.inputs, request.constraints)
        elif request.scenario == SimulationScenario.PRICING:
            return self.pricing_simulator.simulate(request.inputs, request.constraints)
        elif request.scenario == SimulationScenario.PIPELINE:
            return self.pipeline_simulator.simulate(request.inputs, request.constraints)
        elif request.scenario == SimulationScenario.COMBINED:
            return self._run_combined_simulation(request)
        else:
            raise ValueError(f"Unknown simulation scenario: {request.scenario}")
    
    def _run_combined_simulation(self, request: SimulationRequest) -> SimulationOutput:
        """Run a combined simulation across multiple scenarios"""
        # Extract sub-simulations from inputs
        simulations = []
        
        if "market" in request.inputs:
            market_output = self.market_simulator.simulate(
                request.inputs["market"], request.constraints
            )
            simulations.append(("Market", market_output))
        
        if "icp" in request.inputs:
            icp_output = self.icp_simulator.simulate(
                request.inputs["icp"], request.constraints
            )
            simulations.append(("ICP", icp_output))
        
        if "messaging" in request.inputs:
            messaging_output = self.messaging_simulator.simulate(
                request.inputs["messaging"], request.constraints
            )
            simulations.append(("Messaging", messaging_output))
        
        if "channel" in request.inputs:
            channel_output = self.channel_simulator.simulate(
                request.inputs["channel"], request.constraints
            )
            simulations.append(("Channel", channel_output))
        
        if "pricing" in request.inputs:
            pricing_output = self.pricing_simulator.simulate(
                request.inputs["pricing"], request.constraints
            )
            simulations.append(("Pricing", pricing_output))
        
        if "pipeline" in request.inputs:
            pipeline_output = self.pipeline_simulator.simulate(
                request.inputs["pipeline"], request.constraints
            )
            simulations.append(("Pipeline", pipeline_output))
        
        # Combine results
        all_projections = []
        all_assumptions = []
        all_recommendations = []
        
        for name, output in simulations:
            all_projections.extend(output.projections)
            all_assumptions.extend([f"{name}: {assumption}" for assumption in output.assumptions])
            all_recommendations.extend([f"{name}: {rec}" for rec in output.recommendations])
        
        # Calculate overall confidence
        avg_confidence = sum(sim[1].confidence_score for sim in simulations) / len(simulations)
        
        return SimulationOutput(
            summary=f"Combined simulation across {len(simulations)} scenarios",
            assumptions=all_assumptions,
            projections=all_projections,
            recommendations=all_recommendations,
            confidence_score=avg_confidence
        )


class MarketSimulator:
    """Simulates market conditions and competitive landscape"""
    
    def simulate(self, inputs: Dict, constraints: Dict) -> SimulationOutput:
        """Simulate market conditions"""
        category = inputs.get("category", "SaaS")
        competitors = inputs.get("competitors", [])
        price_point = inputs.get("price_point", 100)
        
        # Market size estimates (rough TAM/SAM)
        market_sizes = self._estimate_market_size(category, price_point)
        
        # Competitive analysis
        competitive_landscape = self._analyze_competition(competitors, price_point)
        
        # Saturation risk
        saturation_risk = self._calculate_saturation_risk(market_sizes, competitors)
        
        projections = [
            Projection(
                kpi="TAM",
                low=market_sizes["tam_low"],
                mid=market_sizes["tam_mid"],
                high=market_sizes["tam_high"],
                unit="USD",
                confidence=0.7
            ),
            Projection(
                kpi="SAM",
                low=market_sizes["sam_low"],
                mid=market_sizes["sam_mid"],
                high=market_sizes["sam_high"],
                unit="USD",
                confidence=0.8
            ),
            Projection(
                kpi="Saturation Risk",
                low=saturation_risk * 0.8,
                mid=saturation_risk,
                high=saturation_risk * 1.2,
                unit="%",
                confidence=0.6
            )
        ]
        
        assumptions = [
            "Market size estimates based on industry benchmarks",
            "Competitive analysis assumes similar pricing models",
            "Saturation risk increases with competitor count and market maturity"
        ]
        
        recommendations = [
            "Focus on underserved segments within SAM",
            "Differentiate on unique value propositions",
            "Monitor competitor pricing and feature changes"
        ]
        
        return SimulationOutput(
            summary=f"Market simulation for {category} at ${price_point} price point",
            assumptions=assumptions,
            projections=projections,
            recommendations=recommendations,
            confidence_score=0.75
        )
    
    def _estimate_market_size(self, category: str, price_point: float) -> Dict[str, float]:
        """Estimate TAM and SAM based on category and price point"""
        # Rough estimates (in billions USD)
        base_sizes = {
            "SaaS": {"tam": 200, "sam": 20},
            "Fintech": {"tam": 300, "sam": 30},
            "AI": {"tam": 150, "sam": 15},
            "E-commerce": {"tam": 400, "sam": 40},
        }
        
        base = base_sizes.get(category, {"tam": 100, "sam": 10})
        
        # Adjust for price point (higher price = smaller market)
        price_factor = 1000 / max(price_point, 1)
        
        return {
            "tam_low": base["tam"] * price_factor * 0.7,
            "tam_mid": base["tam"] * price_factor,
            "tam_high": base["tam"] * price_factor * 1.3,
            "sam_low": base["sam"] * price_factor * 0.7,
            "sam_mid": base["sam"] * price_factor,
            "sam_high": base["sam"] * price_factor * 1.3,
        }
    
    def _analyze_competition(self, competitors: List[str], price_point: float) -> Dict:
        """Analyze competitive landscape"""
        return {
            "competitor_count": len(competitors),
            "price_competitiveness": "competitive" if len(competitors) < 5 else "crowded",
            "differentiation_opportunity": "high" if len(competitors) < 3 else "medium"
        }
    
    def _calculate_saturation_risk(self, market_sizes: Dict, competitors: List[str]) -> float:
        """Calculate market saturation risk"""
        base_risk = len(competitors) * 5  # 5% per competitor
        market_size_factor = market_sizes["sam_mid"] / 100  # Normalize to 100B
        return min(100, base_risk / market_size_factor)


# Placeholder classes for other simulators
class ICPSimulator:
    def simulate(self, inputs: Dict, constraints: Dict) -> SimulationOutput:
        return SimulationOutput(
            summary="ICP simulation placeholder",
            assumptions=[],
            projections=[],
            recommendations=[],
            confidence_score=0.0
        )


class MessagingSimulator:
    def simulate(self, inputs: Dict, constraints: Dict) -> SimulationOutput:
        return SimulationOutput(
            summary="Messaging simulation placeholder",
            assumptions=[],
            projections=[],
            recommendations=[],
            confidence_score=0.0
        )


class ChannelMixSimulator:
    def simulate(self, inputs: Dict, constraints: Dict) -> SimulationOutput:
        return SimulationOutput(
            summary="Channel mix simulation placeholder",
            assumptions=[],
            projections=[],
            recommendations=[],
            confidence_score=0.0
        )


class PricingSimulator:
    def simulate(self, inputs: Dict, constraints: Dict) -> SimulationOutput:
        return SimulationOutput(
            summary="Pricing simulation placeholder",
            assumptions=[],
            projections=[],
            recommendations=[],
            confidence_score=0.0
        )


class PipelineSimulator:
    def simulate(self, inputs: Dict, constraints: Dict) -> SimulationOutput:
        return SimulationOutput(
            summary="Pipeline simulation placeholder",
            assumptions=[],
            projections=[],
            recommendations=[],
            confidence_score=0.0
        )
