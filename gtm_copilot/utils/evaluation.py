"""
Evaluation utilities for GTM Copilot

Provides agent performance evaluation and scoring functionality.
"""

import asyncio
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional, Union
from pydantic import BaseModel, Field

from ..utils.logging import get_logger


class EvaluationMetric(BaseModel):
    """Evaluation metric structure"""
    name: str
    value: float
    weight: float = 1.0
    target: Optional[float] = None
    unit: str = ""
    description: str = ""


class AgentEvaluation(BaseModel):
    """Agent evaluation result"""
    agent_id: str
    timestamp: datetime
    overall_score: float
    metrics: List[EvaluationMetric]
    recommendations: List[str]
    status: str = "evaluated"  # evaluated, needs_improvement, excellent


class PipelineEvaluation(BaseModel):
    """Pipeline evaluation result"""
    pipeline_id: str
    timestamp: datetime
    overall_score: float
    agent_evaluations: Dict[str, AgentEvaluation]
    pipeline_metrics: List[EvaluationMetric]
    recommendations: List[str]


async def evaluate_agent_performance(agent_id: str, 
                                   performance_data: Dict[str, Any],
                                   evaluation_criteria: Optional[Dict[str, Any]] = None) -> AgentEvaluation:
    """
    Evaluate agent performance based on metrics and criteria
    
    Args:
        agent_id: ID of the agent to evaluate
        performance_data: Performance data from the agent
        evaluation_criteria: Optional custom evaluation criteria
        
    Returns:
        Agent evaluation result
    """
    logger = get_logger("evaluation")
    
    try:
        # Default evaluation criteria
        default_criteria = {
            "accuracy_weight": 0.3,
            "speed_weight": 0.2,
            "reliability_weight": 0.25,
            "rag_enhancement_weight": 0.25
        }
        
        criteria = evaluation_criteria or default_criteria
        
        # Extract metrics
        metrics = []
        
        # Accuracy metric
        accuracy = performance_data.get("accuracy", 0.0)
        metrics.append(EvaluationMetric(
            name="accuracy",
            value=accuracy,
            weight=criteria["accuracy_weight"],
            target=0.8,
            unit="%",
            description="Accuracy of agent outputs"
        ))
        
        # Speed metric
        avg_duration = performance_data.get("average_duration_seconds", 0.0)
        speed_score = max(0, 1 - (avg_duration / 10))  # Normalize to 0-1
        metrics.append(EvaluationMetric(
            name="speed",
            value=speed_score,
            weight=criteria["speed_weight"],
            target=0.7,
            unit="score",
            description="Processing speed efficiency"
        ))
        
        # Reliability metric
        success_rate = performance_data.get("success_rate", 0.0)
        metrics.append(EvaluationMetric(
            name="reliability",
            value=success_rate,
            weight=criteria["reliability_weight"],
            target=0.95,
            unit="%",
            description="Task completion success rate"
        ))
        
        # RAG enhancement metric
        rag_usage = performance_data.get("rag_enhanced_requests", 0)
        total_requests = performance_data.get("total_requests", 1)
        rag_score = rag_usage / total_requests if total_requests > 0 else 0
        metrics.append(EvaluationMetric(
            name="rag_enhancement",
            value=rag_score,
            weight=criteria["rag_enhancement_weight"],
            target=0.5,
            unit="ratio",
            description="RAG enhancement utilization"
        ))
        
        # Calculate overall score
        overall_score = sum(metric.value * metric.weight for metric in metrics)
        
        # Generate recommendations
        recommendations = []
        if accuracy < 0.8:
            recommendations.append("Improve accuracy through better training data and prompt optimization")
        if speed_score < 0.7:
            recommendations.append("Optimize processing speed through caching and parallelization")
        if success_rate < 0.95:
            recommendations.append("Enhance reliability through better error handling and retry logic")
        if rag_score < 0.5:
            recommendations.append("Increase RAG utilization for better context-aware responses")
        
        # Determine status
        if overall_score >= 0.8:
            status = "excellent"
        elif overall_score >= 0.6:
            status = "evaluated"
        else:
            status = "needs_improvement"
        
        return AgentEvaluation(
            agent_id=agent_id,
            timestamp=datetime.now(),
            overall_score=overall_score,
            metrics=metrics,
            recommendations=recommendations,
            status=status
        )
        
    except Exception as e:
        logger.error(f"Failed to evaluate agent {agent_id}: {str(e)}")
        raise


async def evaluate_pipeline_performance(pipeline_id: str,
                                      pipeline_results: Dict[str, Any],
                                      agent_performance: Dict[str, Dict[str, Any]]) -> PipelineEvaluation:
    """
    Evaluate overall pipeline performance
    
    Args:
        pipeline_id: ID of the pipeline
        pipeline_results: Results from pipeline execution
        agent_performance: Performance data for each agent
        
    Returns:
        Pipeline evaluation result
    """
    logger = get_logger("evaluation")
    
    try:
        # Evaluate each agent
        agent_evaluations = {}
        for agent_id, performance_data in agent_performance.items():
            evaluation = await evaluate_agent_performance(agent_id, performance_data)
            agent_evaluations[agent_id] = evaluation
        
        # Calculate pipeline-level metrics
        pipeline_metrics = []
        
        # Overall success rate
        total_tasks = pipeline_results.get("metadata", {}).get("total_tasks", 0)
        successful_tasks = pipeline_results.get("metadata", {}).get("successful_tasks", 0)
        success_rate = successful_tasks / total_tasks if total_tasks > 0 else 0
        
        pipeline_metrics.append(EvaluationMetric(
            name="pipeline_success_rate",
            value=success_rate,
            weight=0.3,
            target=0.9,
            unit="%",
            description="Overall pipeline success rate"
        ))
        
        # Pipeline duration
        duration = pipeline_results.get("metadata", {}).get("duration_seconds", 0)
        duration_score = max(0, 1 - (duration / 300))  # Normalize to 0-1, target < 5 minutes
        pipeline_metrics.append(EvaluationMetric(
            name="pipeline_efficiency",
            value=duration_score,
            weight=0.2,
            target=0.7,
            unit="score",
            description="Pipeline execution efficiency"
        ))
        
        # Output quality
        output_quality = pipeline_results.get("metadata", {}).get("output_quality_score", 0.0)
        pipeline_metrics.append(EvaluationMetric(
            name="output_quality",
            value=output_quality,
            weight=0.3,
            target=0.8,
            unit="score",
            description="Quality of pipeline outputs"
        ))
        
        # RAG utilization
        rag_enhanced_agents = sum(1 for eval in agent_evaluations.values() 
                                if eval.metrics[-1].value > 0)  # rag_enhancement metric
        rag_utilization = rag_enhanced_agents / len(agent_evaluations) if agent_evaluations else 0
        pipeline_metrics.append(EvaluationMetric(
            name="rag_utilization",
            value=rag_utilization,
            weight=0.2,
            target=0.8,
            unit="ratio",
            description="RAG utilization across agents"
        ))
        
        # Calculate overall pipeline score
        pipeline_score = sum(metric.value * metric.weight for metric in pipeline_metrics)
        
        # Generate pipeline recommendations
        recommendations = []
        if success_rate < 0.9:
            recommendations.append("Improve pipeline reliability through better error handling")
        if duration_score < 0.7:
            recommendations.append("Optimize pipeline performance through parallelization")
        if output_quality < 0.8:
            recommendations.append("Enhance output quality through better agent coordination")
        if rag_utilization < 0.8:
            recommendations.append("Increase RAG utilization across all agents")
        
        # Add agent-specific recommendations
        for agent_id, evaluation in agent_evaluations.items():
            if evaluation.status == "needs_improvement":
                recommendations.append(f"Focus on improving {agent_id} performance")
        
        return PipelineEvaluation(
            pipeline_id=pipeline_id,
            timestamp=datetime.now(),
            overall_score=pipeline_score,
            agent_evaluations=agent_evaluations,
            pipeline_metrics=pipeline_metrics,
            recommendations=recommendations
        )
        
    except Exception as e:
        logger.error(f"Failed to evaluate pipeline {pipeline_id}: {str(e)}")
        raise


def calculate_lead_quality_score(lead_data: Dict[str, Any]) -> float:
    """
    Calculate lead quality score based on various factors
    
    Args:
        lead_data: Lead data dictionary
        
    Returns:
        Quality score between 0 and 1
    """
    try:
        score = 0.0
        weights = {
            "company_size": 0.2,
            "industry_match": 0.15,
            "intent_score": 0.25,
            "contact_quality": 0.2,
            "signal_strength": 0.2
        }
        
        # Company size score
        company_size = lead_data.get("company", {}).get("size", "")
        if company_size in ["51-200", "201-1000"]:
            score += weights["company_size"]
        elif company_size in ["10-50", "1001-5000"]:
            score += weights["company_size"] * 0.7
        
        # Industry match score
        target_industries = ["SaaS", "AI", "Fintech", "Healthcare"]
        company_industry = lead_data.get("company", {}).get("industry", "")
        if company_industry in target_industries:
            score += weights["industry_match"]
        
        # Intent score
        intent_score = lead_data.get("intent_score", 0.0)
        score += (intent_score / 100) * weights["intent_score"]
        
        # Contact quality score
        contacts = lead_data.get("contacts", [])
        if contacts:
            contact = contacts[0]
            if contact.get("email") and contact.get("title"):
                score += weights["contact_quality"]
            elif contact.get("email"):
                score += weights["contact_quality"] * 0.7
        
        # Signal strength score
        signal_strength = lead_data.get("signal_strength", 0.0)
        score += (signal_strength / 100) * weights["signal_strength"]
        
        return min(1.0, score)
        
    except Exception as e:
        logger = get_logger("evaluation")
        logger.error(f"Failed to calculate lead quality score: {str(e)}")
        return 0.0


def evaluate_simulation_accuracy(simulation_results: Dict[str, Any], 
                               actual_results: Optional[Dict[str, Any]] = None) -> float:
    """
    Evaluate simulation accuracy against actual results
    
    Args:
        simulation_results: Results from simulation
        actual_results: Optional actual results for comparison
        
    Returns:
        Accuracy score between 0 and 1
    """
    try:
        if not actual_results:
            # If no actual results, use heuristics
            return 0.7  # Default accuracy for simulations without validation
        
        # Compare key metrics
        metrics_to_compare = ["conversion_rate", "cac", "roi"]
        total_error = 0.0
        
        for metric in metrics_to_compare:
            simulated = simulation_results.get("metrics", {}).get(metric, 0)
            actual = actual_results.get("metrics", {}).get(metric, 0)
            
            if actual > 0:
                error = abs(simulated - actual) / actual
                total_error += error
        
        avg_error = total_error / len(metrics_to_compare)
        accuracy = max(0, 1 - avg_error)
        
        return accuracy
        
    except Exception as e:
        logger = get_logger("evaluation")
        logger.error(f"Failed to evaluate simulation accuracy: {str(e)}")
        return 0.5


async def generate_evaluation_report(evaluations: List[Union[AgentEvaluation, PipelineEvaluation]]) -> Dict[str, Any]:
    """
    Generate a comprehensive evaluation report
    
    Args:
        evaluations: List of evaluations to include in report
        
    Returns:
        Evaluation report dictionary
    """
    try:
        report = {
            "timestamp": datetime.now().isoformat(),
            "summary": {
                "total_evaluations": len(evaluations),
                "average_score": 0.0,
                "excellent_count": 0,
                "needs_improvement_count": 0
            },
            "recommendations": [],
            "detailed_results": []
        }
        
        total_score = 0.0
        excellent_count = 0
        needs_improvement_count = 0
        all_recommendations = []
        
        for evaluation in evaluations:
            total_score += evaluation.overall_score
            
            if hasattr(evaluation, 'status'):
                if evaluation.status == "excellent":
                    excellent_count += 1
                elif evaluation.status == "needs_improvement":
                    needs_improvement_count += 1
            
            all_recommendations.extend(evaluation.recommendations)
            
            # Add detailed result
            detailed_result = {
                "id": getattr(evaluation, 'agent_id', getattr(evaluation, 'pipeline_id', 'unknown')),
                "type": "agent" if hasattr(evaluation, 'agent_id') else "pipeline",
                "score": evaluation.overall_score,
                "status": getattr(evaluation, 'status', 'evaluated'),
                "recommendations": evaluation.recommendations
            }
            report["detailed_results"].append(detailed_result)
        
        # Update summary
        if evaluations:
            report["summary"]["average_score"] = total_score / len(evaluations)
        report["summary"]["excellent_count"] = excellent_count
        report["summary"]["needs_improvement_count"] = needs_improvement_count
        
        # Deduplicate and prioritize recommendations
        unique_recommendations = list(set(all_recommendations))
        report["recommendations"] = unique_recommendations[:10]  # Top 10 recommendations
        
        return report
        
    except Exception as e:
        logger = get_logger("evaluation")
        logger.error(f"Failed to generate evaluation report: {str(e)}")
        return {
            "timestamp": datetime.now().isoformat(),
            "error": str(e),
            "summary": {"total_evaluations": 0, "average_score": 0.0}
        }

