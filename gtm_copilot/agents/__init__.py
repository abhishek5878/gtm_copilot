"""
GTM Copilot Agents Package

Multi-agent AI system for B2B go-to-market operations with RAG-enhanced intelligence.
"""

from .base_agent import BaseAgent
from .signal_agent import SignalAgent
from .leadgen_agent import LeadGenAgent
from .simulation_agent import SimulationAgent
from .messaging_agent import MessagingAgent
from .analytics_agent import AnalyticsAgent
from .orchestrator import Orchestrator

__all__ = [
    "BaseAgent",
    "SignalAgent", 
    "LeadGenAgent",
    "SimulationAgent",
    "MessagingAgent",
    "AnalyticsAgent",
    "Orchestrator",
]

__version__ = "2.0.0"
__description__ = "RAG-Enhanced Multi-Agent AI for B2B GTM Operations"
