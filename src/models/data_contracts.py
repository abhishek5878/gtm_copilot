"""
Data Contracts for GTM OS System

This module defines the standardized data structures used throughout the GTM OS system
for seamless integration between agents and external systems.
"""

from datetime import datetime
from enum import Enum
from typing import Dict, List, Optional, Union
from pydantic import BaseModel, Field


class SourceType(str, Enum):
    """Data source types"""
    REDDIT = "reddit"
    GITHUB = "github"
    JOBS = "jobs"
    NEWS = "news"
    PRODUCT_HUNT = "ph"
    LINKEDIN = "linkedin"
    TWITTER = "twitter"


class SignalType(str, Enum):
    """Types of signals that indicate intent"""
    HIRING_SURGE = "hiring_surge"
    FUNDING_ROUND = "funding_round"
    PRODUCT_LAUNCH = "product_launch"
    TECH_STACK_CHANGE = "tech_stack_change"
    GROWTH_ANNOUNCEMENT = "growth_announcement"
    PARTNERSHIP = "partnership"
    ACQUISITION = "acquisition"
    EXPANSION = "expansion"


class TaskType(str, Enum):
    """Types of tasks the system can handle"""
    LEADS = "leads"
    SIMULATION = "simulation"
    MIXED = "mixed"


class LeadTier(str, Enum):
    """Lead quality tiers"""
    HOT = "hot"
    WARM = "warm"
    COLD = "cold"


class SimulationScenario(str, Enum):
    """Types of GTM simulations"""
    MARKET = "market"
    ICP = "icp"
    MESSAGING = "messaging"
    CHANNEL = "channel"
    PRICING = "pricing"
    PIPELINE = "pipeline"
    COMBINED = "combined"


class EffortLevel(str, Enum):
    """Effort levels for experiments"""
    SMALL = "S"
    MEDIUM = "M"
    LARGE = "L"


class Engagement(BaseModel):
    """Engagement metrics for a lead event"""
    upvotes: Optional[int] = None
    comments: Optional[int] = None
    author_karma: Optional[int] = None
    stars_delta: Optional[int] = None
    contributors: Optional[int] = None
    job_count: Optional[int] = None
    views: Optional[int] = None
    shares: Optional[int] = None


class ICP(BaseModel):
    """Ideal Customer Profile definition"""
    industry: Optional[str] = None
    size: Optional[str] = None  # e.g., "10-50", "50-200", "200+"
    geo: Optional[str] = None
    role: Optional[str] = None
    tech: Optional[List[str]] = None
    price_band: Optional[str] = None  # e.g., "freemium", "mid-market", "enterprise"


class LeadEvent(BaseModel):
    """Raw lead data from sources"""
    company: str
    domain: Optional[str] = None
    source: SourceType
    signal: SignalType
    timestamp: datetime
    engagement: Engagement
    snippet: str
    url: str
    author: Optional[str] = None
    location: Optional[str] = None
    tech_stack: Optional[List[str]] = None
    funding_stage: Optional[str] = None
    employee_count: Optional[int] = None


class LeadCard(BaseModel):
    """Processed lead with score and attribution"""
    lead_id: str
    company: str
    domain: Optional[str] = None
    score: float = Field(ge=0, le=100)
    tier: LeadTier
    why: str  # Explanation of why this lead surfaced
    signals: List[str]  # List of signals that contributed
    actions: List[str] = ["Accept & Push to CRM", "Snooze 3d", "Reject"]
    raw_refs: List[Dict[str, Union[str, datetime]]]  # Source references
    icp_fit_score: Optional[float] = None
    last_updated: datetime = Field(default_factory=datetime.utcnow)


class Intent(BaseModel):
    """Structured intent from user query"""
    task_type: TaskType
    timeframe: Dict[str, Optional[datetime]] = Field(default_factory=dict)
    icp: Optional[ICP] = None
    sources: List[SourceType] = Field(default_factory=list)
    constraints: Dict[str, Union[str, int, float]] = Field(default_factory=dict)
    success_metrics: List[str] = Field(default_factory=list)


class SourcePlan(BaseModel):
    """Plan for fetching data from sources"""
    plan_id: str
    sources: List[Dict[str, Union[str, Dict]]] = Field(default_factory=list)
    cadence: Dict[str, str] = Field(default_factory=dict)  # hot, normal, cold intervals


class SimulationRequest(BaseModel):
    """Input for GTM simulations"""
    scenario: SimulationScenario
    inputs: Dict[str, Union[str, int, float, List, Dict]] = Field(default_factory=dict)
    constraints: Dict[str, Union[str, int, float]] = Field(default_factory=dict)
    timeframe: Dict[str, Optional[datetime]] = Field(default_factory=dict)


class Projection(BaseModel):
    """KPI projection with confidence bands"""
    kpi: str
    low: float
    mid: float
    high: float
    unit: str
    confidence: float = Field(ge=0, le=1)


class SimulationOutput(BaseModel):
    """Forecasted outcomes and recommendations"""
    summary: str
    assumptions: List[str] = Field(default_factory=list)
    projections: List[Projection] = Field(default_factory=list)
    recommendations: List[str] = Field(default_factory=list)
    next_experiments: List["ExperimentSpec"] = Field(default_factory=list)
    confidence_score: float = Field(ge=0, le=1)


class ExperimentTask(BaseModel):
    """Individual task within an experiment"""
    desc: str
    owner: str
    due: Optional[datetime] = None
    completed: bool = False


class ExperimentSpec(BaseModel):
    """Actionable experiment plan"""
    name: str
    hypothesis: str
    variant_A: Dict[str, Union[str, int, float]]
    variant_B: Dict[str, Union[str, int, float]]
    primary_metric: str
    success_criteria: str
    duration_days: Optional[int] = None
    effort: EffortLevel
    owner: str
    tasks: List[ExperimentTask] = Field(default_factory=list)
    risk_notes: Optional[str] = None
    status: str = "planned"  # planned, running, done, paused


# Update forward references
SimulationOutput.model_rebuild()
ExperimentSpec.model_rebuild()
