"""
Base Agent Class for GTM Copilot

Abstract base class providing common functionality for all agents including
RAG integration, monitoring, retry logic, and performance tracking.
"""

import asyncio
import json
import logging
import time
from abc import ABC, abstractmethod
from datetime import datetime
from typing import Any, Dict, List, Optional, Union
from functools import wraps

import openai
from pydantic import BaseModel, Field

from ..utils.logging import get_logger
from ..utils.config import get_config
from ..services.rag.rag_service import RAGService
from ..utils.decorators import retry, monitor_performance, cache_result


class AgentState(BaseModel):
    """Agent state and performance metrics"""
    agent_id: str
    status: str = "idle"  # idle, running, completed, failed
    start_time: Optional[datetime] = None
    end_time: Optional[datetime] = None
    duration: Optional[float] = None
    input_tokens: int = 0
    output_tokens: int = 0
    cost: float = 0.0
    error_count: int = 0
    success_count: int = 0
    rag_queries: int = 0
    rag_context_used: bool = False


class AgentConfig(BaseModel):
    """Configuration for individual agents"""
    agent_id: str
    model: str = "gpt-4"
    temperature: float = 0.1
    max_tokens: int = 4000
    enable_rag: bool = True
    rag_threshold: float = 0.7
    max_retries: int = 3
    retry_delay: float = 1.0
    cache_ttl: int = 3600  # 1 hour
    monitoring_enabled: bool = True


class BaseAgent(ABC):
    """
    Abstract base class for all GTM Copilot agents
    
    Provides:
    - RAG integration for context-aware responses
    - Performance monitoring and metrics
    - Retry logic and error handling
    - Caching for efficiency
    - State management
    """
    
    def __init__(self, agent_id: str, config: Optional[AgentConfig] = None):
        """
        Initialize base agent
        
        Args:
            agent_id: Unique identifier for the agent
            config: Agent-specific configuration
        """
        self.agent_id = agent_id
        self.config = config or AgentConfig(agent_id=agent_id)
        self.logger = get_logger(f"agent.{agent_id}")
        self.state = AgentState(agent_id=agent_id)
        
        # Initialize RAG service
        self.rag_service = RAGService() if self.config.enable_rag else None
        
        # Initialize OpenAI client
        self.openai_client = openai.OpenAI(
            api_key=get_config().openai_api_key,
            timeout=30.0
        )
        
        # Performance tracking
        self.performance_metrics = {
            "total_runs": 0,
            "successful_runs": 0,
            "failed_runs": 0,
            "avg_duration": 0.0,
            "total_cost": 0.0,
            "rag_usage": 0,
        }
    
    @abstractmethod
    async def run(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main agent execution method
        
        Args:
            input_data: Input data for the agent
            
        Returns:
            Agent output and metadata
        """
        pass
    
    @abstractmethod
    def get_prompt_template(self) -> str:
        """Get the prompt template for this agent"""
        pass
    
    @monitor_performance
    @retry(max_retries=3, backoff_factor=2)
    async def execute_with_rag(self, input_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Execute agent with RAG-enhanced context
        
        Args:
            input_data: Input data for the agent
            
        Returns:
            Enhanced output with RAG context
        """
        try:
            self.state.status = "running"
            self.state.start_time = datetime.utcnow()
            
            # Get RAG context if enabled
            rag_context = None
            if self.rag_service and self.config.enable_rag:
                rag_context = await self._get_rag_context(input_data)
                self.state.rag_queries += 1
                if rag_context:
                    self.state.rag_context_used = True
            
            # Prepare enhanced input with RAG context
            enhanced_input = self._enhance_input_with_rag(input_data, rag_context)
            
            # Execute the agent
            result = await self.run(enhanced_input)
            
            # Update state
            self.state.status = "completed"
            self.state.end_time = datetime.utcnow()
            self.state.duration = (self.state.end_time - self.state.start_time).total_seconds()
            self.state.success_count += 1
            
            # Update performance metrics
            self._update_performance_metrics(result)
            
            return result
            
        except Exception as e:
            self.state.status = "failed"
            self.state.error_count += 1
            self.logger.error(f"Agent {self.agent_id} failed: {str(e)}")
            raise
    
    async def _get_rag_context(self, input_data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
        """
        Get relevant context from RAG system
        
        Args:
            input_data: Input data to generate query from
            
        Returns:
            RAG context if found
        """
        try:
            # Generate query from input data
            query = self._generate_rag_query(input_data)
            
            # Search RAG system
            context = await self.rag_service.search(
                query=query,
                top_k=5,
                threshold=self.config.rag_threshold
            )
            
            if context and context.get("documents"):
                self.logger.info(f"RAG context found: {len(context['documents'])} documents")
                return context
            
            return None
            
        except Exception as e:
            self.logger.warning(f"RAG context retrieval failed: {str(e)}")
            return None
    
    def _generate_rag_query(self, input_data: Dict[str, Any]) -> str:
        """
        Generate RAG query from input data
        
        Args:
            input_data: Input data
            
        Returns:
            Query string for RAG search
        """
        # Default implementation - can be overridden by subclasses
        if "query" in input_data:
            return input_data["query"]
        elif "text" in input_data:
            return input_data["text"]
        else:
            return str(input_data)
    
    def _enhance_input_with_rag(self, input_data: Dict[str, Any], rag_context: Optional[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Enhance input data with RAG context
        
        Args:
            input_data: Original input data
            rag_context: RAG context if available
            
        Returns:
            Enhanced input data
        """
        enhanced = input_data.copy()
        
        if rag_context and rag_context.get("documents"):
            # Add RAG context to input
            enhanced["rag_context"] = {
                "documents": rag_context["documents"],
                "scores": rag_context.get("scores", []),
                "metadata": rag_context.get("metadata", {})
            }
            
            # Add context summary
            enhanced["context_summary"] = self._summarize_rag_context(rag_context)
        
        return enhanced
    
    def _summarize_rag_context(self, rag_context: Dict[str, Any]) -> str:
        """
        Summarize RAG context for the agent
        
        Args:
            rag_context: RAG context
            
        Returns:
            Context summary
        """
        documents = rag_context.get("documents", [])
        if not documents:
            return ""
        
        # Create a summary of the most relevant documents
        summaries = []
        for i, doc in enumerate(documents[:3]):  # Top 3 documents
            summary = f"Document {i+1}: {doc.get('title', 'Untitled')} - {doc.get('content', '')[:200]}..."
            summaries.append(summary)
        
        return "\n".join(summaries)
    
    @cache_result(ttl=3600)
    async def _call_llm(self, messages: List[Dict[str, str]], **kwargs) -> Dict[str, Any]:
        """
        Call LLM with caching and monitoring
        
        Args:
            messages: List of message dictionaries
            **kwargs: Additional parameters for OpenAI call
            
        Returns:
            LLM response
        """
        try:
            response = await asyncio.to_thread(
                self.openai_client.chat.completions.create,
                model=self.config.model,
                messages=messages,
                temperature=self.config.temperature,
                max_tokens=self.config.max_tokens,
                **kwargs
            )
            
            # Track token usage
            usage = response.usage
            self.state.input_tokens += usage.prompt_tokens
            self.state.output_tokens += usage.completion_tokens
            
            # Calculate cost (approximate)
            cost = self._calculate_cost(usage.prompt_tokens, usage.completion_tokens)
            self.state.cost += cost
            
            return {
                "content": response.choices[0].message.content,
                "usage": {
                    "prompt_tokens": usage.prompt_tokens,
                    "completion_tokens": usage.completion_tokens,
                    "total_tokens": usage.total_tokens,
                    "cost": cost
                }
            }
            
        except Exception as e:
            self.logger.error(f"LLM call failed: {str(e)}")
            raise
    
    def _calculate_cost(self, prompt_tokens: int, completion_tokens: int) -> float:
        """
        Calculate cost for token usage
        
        Args:
            prompt_tokens: Number of prompt tokens
            completion_tokens: Number of completion tokens
            
        Returns:
            Estimated cost in USD
        """
        # GPT-4 pricing (approximate)
        if self.config.model.startswith("gpt-4"):
            prompt_cost = prompt_tokens * 0.00003  # $0.03 per 1K tokens
            completion_cost = completion_tokens * 0.00006  # $0.06 per 1K tokens
        else:
            # GPT-3.5 pricing
            prompt_cost = prompt_tokens * 0.000002  # $0.002 per 1K tokens
            completion_cost = completion_tokens * 0.000002  # $0.002 per 1K tokens
        
        return prompt_cost + completion_cost
    
    def _update_performance_metrics(self, result: Dict[str, Any]):
        """Update performance metrics after successful execution"""
        self.performance_metrics["total_runs"] += 1
        self.performance_metrics["successful_runs"] += 1
        
        if self.state.duration:
            # Update average duration
            total_duration = self.performance_metrics["avg_duration"] * (self.performance_metrics["total_runs"] - 1)
            self.performance_metrics["avg_duration"] = (total_duration + self.state.duration) / self.performance_metrics["total_runs"]
        
        self.performance_metrics["total_cost"] += self.state.cost
        
        if self.state.rag_context_used:
            self.performance_metrics["rag_usage"] += 1
    
    def get_state(self) -> AgentState:
        """Get current agent state"""
        return self.state
    
    def get_performance_metrics(self) -> Dict[str, Any]:
        """Get performance metrics"""
        return self.performance_metrics.copy()
    
    def reset_state(self):
        """Reset agent state"""
        self.state = AgentState(agent_id=self.agent_id)
    
    def health_check(self) -> Dict[str, Any]:
        """
        Perform health check on the agent
        
        Returns:
            Health status and metrics
        """
        return {
            "agent_id": self.agent_id,
            "status": "healthy",
            "rag_enabled": self.config.enable_rag and self.rag_service is not None,
            "performance_metrics": self.performance_metrics,
            "current_state": self.state.dict(),
            "config": self.config.dict()
        }
