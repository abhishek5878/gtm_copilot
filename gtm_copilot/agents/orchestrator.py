"""
Orchestrator for GTM Copilot

Main coordinator that manages the multi-agent pipeline for GTM operations.
Provides intelligent routing, context sharing, and result aggregation.
"""

import asyncio
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional, Union
from pydantic import BaseModel, Field

from .base_agent import BaseAgent, AgentConfig
from .signal_agent import SignalAgent
from .leadgen_agent import LeadGenAgent
from .simulation_agent import SimulationAgent
from .messaging_agent import MessagingAgent
from .analytics_agent import AnalyticsAgent
from ...utils.logging import get_logger


class PipelineConfig(BaseModel):
    """Configuration for the GTM pipeline"""
    enable_signal_collection: bool = True
    enable_lead_generation: bool = True
    enable_simulation: bool = True
    enable_messaging: bool = True
    enable_analytics: bool = True
    enable_rag_enhancement: bool = True
    parallel_execution: bool = True
    max_concurrent_agents: int = 3


class PipelineRequest(BaseModel):
    """Request for GTM pipeline execution"""
    query: str
    task_type: str  # "signals", "leads", "simulation", "messaging", "full_pipeline"
    parameters: Dict[str, Any] = Field(default_factory=dict)
    priority: str = "normal"  # low, normal, high
    timeout_seconds: int = 300


class PipelineResult(BaseModel):
    """Result from GTM pipeline execution"""
    request_id: str
    status: str  # running, completed, failed
    results: Dict[str, Any] = Field(default_factory=dict)
    metadata: Dict[str, Any] = Field(default_factory=dict)
    execution_time: float = 0.0
    agent_metrics: Dict[str, Any] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=datetime.utcnow)


class Orchestrator(BaseAgent):
    """
    Main orchestrator for GTM Copilot
    
    Coordinates all agents and provides:
    - Intelligent request routing
    - Context sharing between agents
    - Result aggregation and optimization
    - Performance monitoring
    - RAG-enhanced decision making
    """
    
    def __init__(self, config: Optional[AgentConfig] = None):
        """Initialize Orchestrator"""
        super().__init__("orchestrator", config)
        
        # Initialize all agents
        self.agents = {
            "signal": SignalAgent(),
            "leadgen": LeadGenAgent(),
            "simulation": SimulationAgent(),
            "messaging": MessagingAgent(),
            "analytics": AnalyticsAgent()
        }
        
        # Pipeline configuration
        self.pipeline_config = PipelineConfig()
        
        # Request tracking
        self.active_requests: Dict[str, PipelineRequest] = {}
        self.completed_requests: Dict[str, PipelineResult] = {}
        
        # Performance tracking
        self.pipeline_metrics = {
            "total_requests": 0,
            "successful_requests": 0,
            "failed_requests": 0,
            "avg_execution_time": 0.0,
            "rag_usage_count": 0,
            "agent_utilization": {}
        }
    
    async def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main orchestrator execution
        
        Args:
            input_data: Input data containing request details
            
        Returns:
            Pipeline execution result
        """
        try:
            # Parse request
            request = PipelineRequest(**input_data)
            request_id = f"req_{datetime.utcnow().strftime('%Y%m%d_%H%M%S_%f')}"
            
            self.logger.info(f"Processing request {request_id}: {request.task_type}")
            
            # Update pipeline config from input
            self._update_pipeline_config(input_data)
            
            # Get RAG context for the entire pipeline
            rag_context = await self._get_pipeline_context(request)
            
            # Execute pipeline based on task type
            start_time = datetime.utcnow()
            
            if request.task_type == "full_pipeline":
                result = await self._execute_full_pipeline(request, rag_context)
            else:
                result = await self._execute_single_task(request, rag_context)
            
            execution_time = (datetime.utcnow() - start_time).total_seconds()
            
            # Create pipeline result
            pipeline_result = PipelineResult(
                request_id=request_id,
                status="completed",
                results=result,
                metadata={
                    "task_type": request.task_type,
                    "priority": request.priority,
                    "rag_enhanced": bool(rag_context),
                    "agents_used": list(result.keys())
                },
                execution_time=execution_time,
                agent_metrics=self._collect_agent_metrics()
            )
            
            # Store result
            self.completed_requests[request_id] = pipeline_result
            
            # Update metrics
            self._update_pipeline_metrics(pipeline_result)
            
            return {
                "request_id": request_id,
                "status": "completed",
                "results": result,
                "metadata": pipeline_result.metadata,
                "execution_time": execution_time
            }
            
        except Exception as e:
            self.logger.error(f"Pipeline execution failed: {str(e)}")
            return {
                "status": "failed",
                "error": str(e),
                "metadata": {"task_type": input_data.get("task_type", "unknown")}
            }
    
    def get_prompt_template(self) -> str:
        """Get prompt template for pipeline optimization"""
        return """
        You are a GTM Pipeline Optimizer. Analyze the following request and optimize the execution:
        
        Task Type: {task_type}
        Query: {query}
        Parameters: {parameters}
        
        RAG Context: {rag_context}
        
        Please provide:
        1. Optimal agent sequence
        2. Resource allocation recommendations
        3. Expected execution time
        4. Success probability
        5. Key dependencies and risks
        """
    
    async def _execute_full_pipeline(self, request: PipelineRequest, 
                                   rag_context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Execute the full GTM pipeline
        
        Args:
            request: Pipeline request
            rag_context: RAG context for enhancement
            
        Returns:
            Complete pipeline results
        """
        results = {}
        
        try:
            # Step 1: Signal Collection
            if self.pipeline_config.enable_signal_collection:
                self.logger.info("Executing signal collection...")
                signal_result = await self.agents["signal"].execute_with_rag({
                    "keywords": request.parameters.get("keywords", []),
                    "industries": request.parameters.get("industries", []),
                    "sources": request.parameters.get("sources", ["reddit", "github", "jobs", "news"]),
                    "time_window_hours": request.parameters.get("time_window_hours", 24)
                })
                results["signals"] = signal_result
            
            # Step 2: Lead Generation
            if self.pipeline_config.enable_lead_generation and "signals" in results:
                self.logger.info("Executing lead generation...")
                lead_result = await self.agents["leadgen"].execute_with_rag({
                    "signals": results["signals"].get("signals", []),
                    "enable_contact_enrichment": True,
                    "enable_intent_analysis": True
                })
                results["leads"] = lead_result
            
            # Step 3: GTM Simulation
            if self.pipeline_config.enable_simulation and "leads" in results:
                self.logger.info("Executing GTM simulation...")
                simulation_result = await self.agents["simulation"].execute_with_rag({
                    "leads": results["leads"].get("leads", []),
                    "scenarios": request.parameters.get("scenarios", ["market", "icp", "messaging", "pricing"]),
                    "budget": request.parameters.get("budget", 10000)
                })
                results["simulation"] = simulation_result
            
            # Step 4: Messaging Generation
            if self.pipeline_config.enable_messaging and "leads" in results:
                self.logger.info("Executing messaging generation...")
                messaging_result = await self.agents["messaging"].execute_with_rag({
                    "leads": results["leads"].get("leads", []),
                    "message_type": request.parameters.get("message_type", "outreach"),
                    "tone": request.parameters.get("tone", "professional")
                })
                results["messaging"] = messaging_result
            
            # Step 5: Analytics and Insights
            if self.pipeline_config.enable_analytics:
                self.logger.info("Executing analytics...")
                analytics_result = await self.agents["analytics"].execute_with_rag({
                    "pipeline_results": results,
                    "metrics": request.parameters.get("metrics", ["performance", "roi", "optimization"])
                })
                results["analytics"] = analytics_result
            
            return results
            
        except Exception as e:
            self.logger.error(f"Full pipeline execution failed: {str(e)}")
            raise
    
    async def _execute_single_task(self, request: PipelineRequest, 
                                 rag_context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Execute a single task
        
        Args:
            request: Pipeline request
            rag_context: RAG context for enhancement
            
        Returns:
            Task result
        """
        agent_mapping = {
            "signals": "signal",
            "leads": "leadgen",
            "simulation": "simulation",
            "messaging": "messaging",
            "analytics": "analytics"
        }
        
        agent_name = agent_mapping.get(request.task_type)
        if not agent_name or agent_name not in self.agents:
            raise ValueError(f"Unknown task type: {request.task_type}")
        
        self.logger.info(f"Executing {request.task_type} with {agent_name} agent...")
        
        # Execute agent with RAG enhancement
        result = await self.agents[agent_name].execute_with_rag(request.parameters)
        
        return {request.task_type: result}
    
    async def _get_pipeline_context(self, request: PipelineRequest) -> Optional[Dict[str, Any]]:
        """
        Get RAG context for pipeline execution
        
        Args:
            request: Pipeline request
            
        Returns:
            RAG context if available
        """
        try:
            # Generate context query based on task type and parameters
            query_parts = [request.query]
            
            if request.task_type == "full_pipeline":
                query_parts.append("GTM pipeline optimization best practices")
            
            # Add industry context if available
            industries = request.parameters.get("industries", [])
            if industries:
                query_parts.extend([f"{industry} industry GTM strategies" for industry in industries])
            
            # Add specific task context
            task_context = {
                "signals": "startup signal collection strategies",
                "leads": "B2B lead generation and scoring",
                "simulation": "GTM funnel simulation and ROI modeling",
                "messaging": "B2B messaging and positioning strategies",
                "analytics": "GTM performance analytics and optimization"
            }
            
            if request.task_type in task_context:
                query_parts.append(task_context[request.task_type])
            
            query = " ".join(query_parts)
            
            # Get RAG context
            context = await self.rag_service.search(
                query=query,
                top_k=5,
                threshold=0.6
            )
            
            return context
            
        except Exception as e:
            self.logger.warning(f"Failed to get pipeline context: {str(e)}")
            return None
    
    def _collect_agent_metrics(self) -> Dict[str, Any]:
        """Collect metrics from all agents"""
        metrics = {}
        for agent_name, agent in self.agents.items():
            try:
                metrics[agent_name] = {
                    "performance": agent.get_performance_metrics(),
                    "state": agent.get_state().dict(),
                    "health": agent.health_check()
                }
            except Exception as e:
                self.logger.warning(f"Failed to collect metrics for {agent_name}: {str(e)}")
                metrics[agent_name] = {"error": str(e)}
        
        return metrics
    
    def _update_pipeline_config(self, input_data: Dict[str, Any]):
        """Update pipeline configuration from input data"""
        if "enable_signal_collection" in input_data:
            self.pipeline_config.enable_signal_collection = input_data["enable_signal_collection"]
        
        if "enable_lead_generation" in input_data:
            self.pipeline_config.enable_lead_generation = input_data["enable_lead_generation"]
        
        if "enable_simulation" in input_data:
            self.pipeline_config.enable_simulation = input_data["enable_simulation"]
        
        if "enable_messaging" in input_data:
            self.pipeline_config.enable_messaging = input_data["enable_messaging"]
        
        if "enable_analytics" in input_data:
            self.pipeline_config.enable_analytics = input_data["enable_analytics"]
        
        if "enable_rag_enhancement" in input_data:
            self.pipeline_config.enable_rag_enhancement = input_data["enable_rag_enhancement"]
        
        if "parallel_execution" in input_data:
            self.pipeline_config.parallel_execution = input_data["parallel_execution"]
    
    def _update_pipeline_metrics(self, result: PipelineResult):
        """Update pipeline performance metrics"""
        self.pipeline_metrics["total_requests"] += 1
        self.pipeline_metrics["successful_requests"] += 1
        
        # Update average execution time
        total_time = self.pipeline_metrics["avg_execution_time"] * (self.pipeline_metrics["total_requests"] - 1)
        self.pipeline_metrics["avg_execution_time"] = (total_time + result.execution_time) / self.pipeline_metrics["total_requests"]
        
        # Update RAG usage
        if result.metadata.get("rag_enhanced"):
            self.pipeline_metrics["rag_usage_count"] += 1
        
        # Update agent utilization
        agents_used = result.metadata.get("agents_used", [])
        for agent in agents_used:
            if agent not in self.pipeline_metrics["agent_utilization"]:
                self.pipeline_metrics["agent_utilization"][agent] = 0
            self.pipeline_metrics["agent_utilization"][agent] += 1
    
    async def get_pipeline_statistics(self) -> Dict[str, Any]:
        """Get pipeline statistics"""
        return {
            "agent_id": self.agent_id,
            "pipeline_metrics": self.pipeline_metrics,
            "performance_metrics": self.performance_metrics,
            "pipeline_config": self.pipeline_config.dict(),
            "active_requests": len(self.active_requests),
            "completed_requests": len(self.completed_requests),
            "agent_health": {name: agent.health_check() for name, agent in self.agents.items()}
        }
    
    async def optimize_pipeline(self, request: PipelineRequest) -> Dict[str, Any]:
        """
        Optimize pipeline execution for a request
        
        Args:
            request: Pipeline request to optimize
            
        Returns:
            Optimization recommendations
        """
        try:
            # Get RAG context for optimization
            rag_context = await self._get_pipeline_context(request)
            
            # Prepare optimization prompt
            prompt = self.get_prompt_template().format(
                task_type=request.task_type,
                query=request.query,
                parameters=str(request.parameters),
                rag_context=rag_context.get("context_summary", "") if rag_context else ""
            )
            
            # Call LLM for optimization
            messages = [
                {"role": "system", "content": "You are a GTM pipeline optimization expert."},
                {"role": "user", "content": prompt}
            ]
            
            response = await self._call_llm(messages)
            
            return {
                "optimization_recommendations": response["content"],
                "rag_enhanced": bool(rag_context),
                "request_id": f"opt_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}"
            }
            
        except Exception as e:
            self.logger.error(f"Pipeline optimization failed: {str(e)}")
            return {"error": str(e)}
    
    async def get_request_status(self, request_id: str) -> Optional[PipelineResult]:
        """Get status of a specific request"""
        if request_id in self.active_requests:
            return PipelineResult(
                request_id=request_id,
                status="running",
                metadata={"started_at": datetime.utcnow().isoformat()}
            )
        elif request_id in self.completed_requests:
            return self.completed_requests[request_id]
        else:
            return None

