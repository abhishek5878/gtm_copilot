"""
Intent Parser Agent for GTM OS

Converts free-text user goals and queries into structured intent objects that can be
processed by other agents in the system.
"""

import re
from datetime import datetime, timedelta
from typing import Dict, List, Optional, Union

from src.models.data_contracts import (
    ICP,
    Intent,
    SourceType,
    TaskType,
)


class IntentParserAgent:
    """Agent that parses user intent from natural language queries"""
    
    def __init__(self):
        """Initialize the intent parser with patterns and mappings"""
        # Task type patterns
        self.task_patterns = {
            TaskType.LEADS: [
                r"find.*leads?",
                r"discover.*companies?",
                r"search.*for.*",
                r"who.*hiring",
                r"companies?.*hiring",
                r"startups?.*hiring",
                r"funded.*companies?",
                r"companies?.*funding",
            ],
            TaskType.SIMULATION: [
                r"simulate",
                r"compare",
                r"which.*wins?",
                r"test.*vs",
                r"forecast",
                r"predict",
                r"what.*if",
                r"budget.*allocation",
            ],
            TaskType.MIXED: [
                r"find.*and.*simulate",
                r"leads?.*and.*compare",
                r"discover.*then.*test",
            ]
        }
        
        # Timeframe patterns
        self.timeframe_patterns = {
            "last_7_days": [
                r"last\s+7\s+days?",
                r"past\s+week",
                r"7\s+days?",
                r"week",
            ],
            "last_30_days": [
                r"last\s+30\s+days?",
                r"past\s+month",
                r"30\s+days?",
                r"month",
            ],
            "last_90_days": [
                r"last\s+90\s+days?",
                r"past\s+quarter",
                r"90\s+days?",
                r"quarter",
            ],
            "last_24_hours": [
                r"last\s+24\s+hours?",
                r"past\s+day",
                r"today",
                r"yesterday",
            ]
        }
        
        # Industry patterns
        self.industry_patterns = {
            "saas": [r"saas", r"software", r"tech", r"startup"],
            "fintech": [r"fintech", r"financial", r"payments?", r"banking"],
            "healthtech": [r"healthtech", r"healthcare", r"medical"],
            "ecommerce": [r"ecommerce", r"retail", r"shopping"],
            "ai": [r"ai", r"artificial\s+intelligence", r"machine\s+learning", r"ml"],
            "cybersecurity": [r"cybersecurity", r"security", r"infosec"],
        }
        
        # Company size patterns
        self.size_patterns = {
            "10-50": [r"10-50", r"small", r"seed", r"early\s+stage"],
            "50-200": [r"50-200", r"medium", r"series\s+a", r"growth"],
            "200+": [r"200\+", r"large", r"enterprise", r"series\s+b\+"],
        }
        
        # Role patterns
        self.role_patterns = {
            "revops": [r"revops", r"revenue\s+operations", r"sales\s+ops"],
            "sales": [r"sales", r"account\s+executive", r"ae"],
            "marketing": [r"marketing", r"growth", r"demand\s+gen"],
            "engineering": [r"engineering", r"developer", r"software\s+engineer"],
            "product": [r"product", r"product\s+manager", r"pm"],
            "operations": [r"operations", r"ops", r"business\s+operations"],
        }
        
        # Source patterns
        self.source_patterns = {
            SourceType.REDDIT: [r"reddit", r"r/\w+"],
            SourceType.GITHUB: [r"github", r"repo", r"repository"],
            SourceType.JOBS: [r"jobs?", r"hiring", r"careers?", r"linkedin\s+jobs?"],
            SourceType.NEWS: [r"news", r"techcrunch", r"funding", r"announcement"],
            SourceType.PRODUCT_HUNT: [r"product\s+hunt", r"ph", r"launch"],
            SourceType.LINKEDIN: [r"linkedin", r"posts?", r"company\s+page"],
            SourceType.TWITTER: [r"twitter", r"tweets?", r"x\.com"],
        }
        
        # Constraint patterns
        self.constraint_patterns = {
            "budget": r"(\$[\d,]+|\d+\s*k|\d+\s*usd)",
            "speed": r"(fast|quick|urgent|asap)",
            "data_privacy": r"(gdpr|privacy|compliance)",
        }
        
        # Success metric patterns
        self.success_metric_patterns = {
            "meetings": [r"meetings?", r"calls?", r"demos?"],
            "signups": [r"signups?", r"trials?", r"activations?"],
            "paid": [r"paid", r"revenue", r"sales"],
            "cac": [r"cac", r"cost\s+per\s+acquisition"],
            "time_to_first_lead": [r"time\s+to\s+first\s+lead", r"ttfl"],
        }
    
    def parse_intent(self, query: str) -> Intent:
        """
        Parse user query into structured intent
        
        Args:
            query: Natural language query from user
            
        Returns:
            Structured Intent object
        """
        query_lower = query.lower()
        
        # Determine task type
        task_type = self._extract_task_type(query_lower)
        
        # Extract timeframe
        timeframe = self._extract_timeframe(query_lower)
        
        # Extract ICP
        icp = self._extract_icp(query_lower)
        
        # Extract sources
        sources = self._extract_sources(query_lower)
        
        # Extract constraints
        constraints = self._extract_constraints(query_lower)
        
        # Extract success metrics
        success_metrics = self._extract_success_metrics(query_lower)
        
        return Intent(
            task_type=task_type,
            timeframe=timeframe,
            icp=icp,
            sources=sources,
            constraints=constraints,
            success_metrics=success_metrics
        )
    
    def _extract_task_type(self, query: str) -> TaskType:
        """Extract task type from query"""
        # Check for mixed tasks first
        for pattern in self.task_patterns[TaskType.MIXED]:
            if re.search(pattern, query, re.IGNORECASE):
                return TaskType.MIXED
        
        # Check for simulation tasks
        for pattern in self.task_patterns[TaskType.SIMULATION]:
            if re.search(pattern, query, re.IGNORECASE):
                return TaskType.SIMULATION
        
        # Check for lead tasks
        for pattern in self.task_patterns[TaskType.LEADS]:
            if re.search(pattern, query, re.IGNORECASE):
                return TaskType.LEADS
        
        # Default to leads if no clear pattern
        return TaskType.LEADS
    
    def _extract_timeframe(self, query: str) -> Dict[str, Optional[datetime]]:
        """Extract timeframe from query"""
        now = datetime.utcnow()
        
        for timeframe_key, patterns in self.timeframe_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query, re.IGNORECASE):
                    if timeframe_key == "last_24_hours":
                        return {"from": now - timedelta(days=1), "to": now}
                    elif timeframe_key == "last_7_days":
                        return {"from": now - timedelta(days=7), "to": now}
                    elif timeframe_key == "last_30_days":
                        return {"from": now - timedelta(days=30), "to": now}
                    elif timeframe_key == "last_90_days":
                        return {"from": now - timedelta(days=90), "to": now}
        
        # Default to last 7 days if no timeframe specified
        return {"from": now - timedelta(days=7), "to": now}
    
    def _extract_icp(self, query: str) -> Optional[ICP]:
        """Extract ICP information from query"""
        industry = None
        size = None
        geo = None
        role = None
        tech = None
        price_band = None
        
        # Extract industry
        for industry_key, patterns in self.industry_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query, re.IGNORECASE):
                    industry = industry_key
                    break
            if industry:
                break
        
        # Extract company size
        for size_key, patterns in self.size_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query, re.IGNORECASE):
                    size = size_key
                    break
            if size:
                break
        
        # Extract geography (simple patterns)
        geo_patterns = {
            "us": [r"us", r"usa", r"united\s+states", r"america"],
            "eu": [r"eu", r"europe", r"european"],
            "uk": [r"uk", r"united\s+kingdom", r"britain"],
        }
        
        for geo_key, patterns in geo_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query, re.IGNORECASE):
                    geo = geo_key
                    break
            if geo:
                break
        
        # Extract role
        for role_key, patterns in self.role_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query, re.IGNORECASE):
                    role = role_key
                    break
            if role:
                break
        
        # Extract tech stack (simple keywords)
        tech_keywords = ["python", "javascript", "react", "node", "aws", "gcp", "azure", "docker", "kubernetes"]
        tech = []
        for tech_keyword in tech_keywords:
            if re.search(rf"\b{tech_keyword}\b", query, re.IGNORECASE):
                tech.append(tech_keyword)
        
        # Extract price band
        price_patterns = {
            "freemium": [r"freemium", r"free\s+tier"],
            "mid-market": [r"mid.?market", r"medium\s+market"],
            "enterprise": [r"enterprise", r"enterprise\s+grade"],
        }
        
        for price_key, patterns in price_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query, re.IGNORECASE):
                    price_band = price_key
                    break
            if price_band:
                break
        
        # Only return ICP if we found some meaningful information
        if any([industry, size, geo, role, tech, price_band]):
            return ICP(
                industry=industry,
                size=size,
                geo=geo,
                role=role,
                tech=tech if tech else None,
                price_band=price_band
            )
        
        return None
    
    def _extract_sources(self, query: str) -> List[SourceType]:
        """Extract data sources from query"""
        sources = []
        
        for source_type, patterns in self.source_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query, re.IGNORECASE):
                    sources.append(source_type)
                    break
        
        # If no sources specified, return common defaults
        if not sources:
            sources = [SourceType.REDDIT, SourceType.JOBS, SourceType.NEWS]
        
        return sources
    
    def _extract_constraints(self, query: str) -> Dict[str, Union[str, int, float]]:
        """Extract constraints from query"""
        constraints = {}
        
        # Extract budget
        budget_match = re.search(self.constraint_patterns["budget"], query, re.IGNORECASE)
        if budget_match:
            budget_str = budget_match.group(1)
            # Convert to number
            budget_str = budget_str.replace("$", "").replace(",", "")
            if "k" in budget_str.lower():
                budget_str = budget_str.lower().replace("k", "")
                constraints["budget"] = int(budget_str) * 1000
            else:
                constraints["budget"] = int(budget_str)
        
        # Extract speed
        if re.search(self.constraint_patterns["speed"], query, re.IGNORECASE):
            constraints["speed"] = "fast"
        
        # Extract data privacy
        if re.search(self.constraint_patterns["data_privacy"], query, re.IGNORECASE):
            constraints["data_privacy"] = "strict"
        
        return constraints
    
    def _extract_success_metrics(self, query: str) -> List[str]:
        """Extract success metrics from query"""
        metrics = []
        
        for metric_key, patterns in self.success_metric_patterns.items():
            for pattern in patterns:
                if re.search(pattern, query, re.IGNORECASE):
                    metrics.append(metric_key)
                    break
        
        # Default metrics if none specified
        if not metrics:
            metrics = ["meetings", "signups"]
        
        return metrics
    
    def validate_intent(self, intent: Intent) -> Dict[str, str]:
        """
        Validate parsed intent and return any issues
        
        Args:
            intent: Parsed intent to validate
            
        Returns:
            Dictionary of validation issues (empty if valid)
        """
        issues = {}
        
        # Check for required fields based on task type
        if intent.task_type == TaskType.LEADS:
            if not intent.icp and not intent.sources:
                issues["icp_or_sources"] = "Lead discovery requires either ICP definition or specific sources"
        
        elif intent.task_type == TaskType.SIMULATION:
            if not intent.constraints.get("budget") and "budget" not in intent.success_metrics:
                issues["simulation_inputs"] = "Simulation requires budget constraints or budget-related metrics"
        
        # Check timeframe validity
        if intent.timeframe.get("from") and intent.timeframe.get("to"):
            if intent.timeframe["from"] >= intent.timeframe["to"]:
                issues["timeframe"] = "Start time must be before end time"
        
        return issues
    
    def enhance_intent(self, intent: Intent) -> Intent:
        """
        Enhance intent with additional context and defaults
        
        Args:
            intent: Basic parsed intent
            
        Returns:
            Enhanced intent with additional context
        """
        # Add default sources if none specified
        if not intent.sources:
            if intent.task_type == TaskType.LEADS:
                intent.sources = [SourceType.REDDIT, SourceType.JOBS, SourceType.NEWS]
            elif intent.task_type == TaskType.SIMULATION:
                intent.sources = [SourceType.PRODUCT_HUNT, SourceType.LINKEDIN]
        
        # Add default success metrics if none specified
        if not intent.success_metrics:
            if intent.task_type == TaskType.LEADS:
                intent.success_metrics = ["meetings", "signups"]
            elif intent.task_type == TaskType.SIMULATION:
                intent.success_metrics = ["cac", "signups"]
        
        # Add default timeframe if none specified
        if not intent.timeframe.get("from"):
            now = datetime.utcnow()
            intent.timeframe = {"from": now - timedelta(days=7), "to": now}
        
        return intent
