"""
Company Enrichment Service for GTM Copilot

Enriches company data with additional information from various sources.
"""

import asyncio
from typing import Any, Dict, List, Optional

from ...utils.config import get_config
from ...utils.logging import get_logger


class CompanyEnricher:
    """Company enrichment service"""
    
    def __init__(self):
        """Initialize company enricher"""
        self.logger = get_logger("company_enricher")
        self.config = get_config()
    
    async def enrich_company(self, company_name: str) -> Optional[Dict[str, Any]]:
        """
        Enrich company data
        
        Args:
            company_name: Name of the company to enrich
            
        Returns:
            Enriched company data
        """
        try:
            self.logger.info(f"Enriching company data for: {company_name}")
            
            # For demo purposes, return mock enriched data
            # In a real implementation, this would call Apollo, Clearbit, etc.
            enriched_data = self._generate_mock_enrichment(company_name)
            
            if enriched_data:
                self.logger.info(f"Successfully enriched data for {company_name}")
            
            return enriched_data
            
        except Exception as e:
            self.logger.error(f"Failed to enrich company {company_name}: {str(e)}")
            return None
    
    def _generate_mock_enrichment(self, company_name: str) -> Dict[str, Any]:
        """Generate mock company enrichment data"""
        
        # Mock company data based on company name
        mock_data = {
            "TechFlow": {
                "domain": "techflow.com",
                "industry": "SaaS",
                "size": "50-200",
                "funding_stage": "Series B",
                "location": "San Francisco, CA",
                "tech_stack": ["Python", "React", "AWS", "PostgreSQL"],
                "revenue": "$10M-$50M",
                "employees": 150,
                "founded": 2018
            },
            "DataSync": {
                "domain": "datasync.io",
                "industry": "Data & Analytics",
                "size": "10-50",
                "funding_stage": "Series A",
                "location": "New York, NY",
                "tech_stack": ["Python", "JavaScript", "GCP", "MongoDB"],
                "revenue": "$1M-$10M",
                "employees": 35,
                "founded": 2020
            },
            "CloudScale": {
                "domain": "cloudscale.com",
                "industry": "Cloud Infrastructure",
                "size": "200-500",
                "funding_stage": "Series C",
                "location": "Austin, TX",
                "tech_stack": ["Go", "Kubernetes", "AWS", "Redis"],
                "revenue": "$50M-$100M",
                "employees": 300,
                "founded": 2017
            },
            "AIWorks": {
                "domain": "aiworks.ai",
                "industry": "Artificial Intelligence",
                "size": "50-200",
                "funding_stage": "Series B",
                "location": "Boston, MA",
                "tech_stack": ["Python", "TensorFlow", "Azure", "Elasticsearch"],
                "revenue": "$10M-$50M",
                "employees": 120,
                "founded": 2019
            },
            "SaaSify": {
                "domain": "saasify.com",
                "industry": "SaaS Management",
                "size": "10-50",
                "funding_stage": "Seed",
                "location": "Seattle, WA",
                "tech_stack": ["Node.js", "Vue.js", "AWS", "MySQL"],
                "revenue": "$1M-$10M",
                "employees": 25,
                "founded": 2021
            }
        }
        
        # Try to find exact match first
        if company_name in mock_data:
            return mock_data[company_name]
        
        # Try partial match
        for key, data in mock_data.items():
            if key.lower() in company_name.lower() or company_name.lower() in key.lower():
                return data
        
        # Return default data if no match found
        return {
            "domain": f"{company_name.lower().replace(' ', '')}.com",
            "industry": "Technology",
            "size": "10-50",
            "funding_stage": "Unknown",
            "location": "Unknown",
            "tech_stack": ["Unknown"],
            "revenue": "Unknown",
            "employees": 50,
            "founded": 2020
        }
    
    async def get_company_technographics(self, company_name: str) -> List[str]:
        """Get company technographics"""
        enriched_data = await self.enrich_company(company_name)
        return enriched_data.get("tech_stack", []) if enriched_data else []
    
    async def get_company_size(self, company_name: str) -> Optional[str]:
        """Get company size"""
        enriched_data = await self.enrich_company(company_name)
        return enriched_data.get("size") if enriched_data else None
    
    async def get_company_industry(self, company_name: str) -> Optional[str]:
        """Get company industry"""
        enriched_data = await self.enrich_company(company_name)
        return enriched_data.get("industry") if enriched_data else None

