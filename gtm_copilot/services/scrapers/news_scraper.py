"""
News Scraper for GTM Copilot

Collects startup news and announcements from various news sources.
"""

import asyncio
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional

from ...utils.config import get_config
from ...utils.logging import get_logger


class NewsScraper:
    """News scraper for collecting startup signals"""
    
    def __init__(self):
        """Initialize news scraper"""
        self.logger = get_logger("news_scraper")
        self.config = get_config()
    
    async def collect_signals(self, search_params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Collect signals from news sources
        
        Args:
            search_params: Search parameters including keywords, time window, etc.
            
        Returns:
            List of news signals
        """
        try:
            self.logger.info("Collecting news signals...")
            
            # Extract search parameters
            keywords = search_params.get("keywords", [])
            time_window_hours = search_params.get("time_window", 24)
            min_engagement = search_params.get("min_engagement", 5)
            
            # For demo purposes, return mock data
            mock_signals = self._generate_mock_signals(keywords, time_window_hours, min_engagement)
            
            self.logger.info(f"Collected {len(mock_signals)} news signals")
            return mock_signals
            
        except Exception as e:
            self.logger.error(f"Failed to collect news signals: {str(e)}")
            return []
    
    def _generate_mock_signals(self, keywords: List[str], time_window_hours: int, min_engagement: int) -> List[Dict[str, Any]]:
        """Generate mock news signals for demonstration"""
        
        mock_companies = [
            "TechFlow", "DataSync", "CloudScale", "AIWorks", "SaaSify",
            "StartupHub", "InnovateCorp", "DigitalFlow", "SmartTech", "FutureSoft"
        ]
        
        mock_headlines = [
            "TechFlow Raises $50M Series B Funding",
            "DataSync Launches AI-Powered Analytics Platform",
            "CloudScale Expands to European Markets",
            "AIWorks Partners with Fortune 500 Companies",
            "SaaSify Reports 300% Year-over-Year Growth",
            "StartupHub Acquires Competitor for $25M",
            "InnovateCorp Announces New Product Line",
            "DigitalFlow Secures Major Enterprise Contract",
            "SmartTech Named to Inc. 5000 List",
            "FutureSoft IPO Plans Revealed"
        ]
        
        mock_content = [
            "TechFlow, a leading AI-powered analytics company, has raised $50 million in Series B funding to expand its product offerings and enter new markets.",
            "DataSync today announced the launch of its revolutionary AI-powered analytics platform, designed to help businesses make data-driven decisions.",
            "CloudScale, the cloud infrastructure provider, has announced its expansion into European markets with new data centers in London and Frankfurt.",
            "AIWorks has formed strategic partnerships with several Fortune 500 companies to deploy its AI solutions across their operations.",
            "SaaSify, the SaaS management platform, has reported impressive 300% year-over-year growth, driven by increased demand for cloud solutions.",
            "StartupHub has acquired its main competitor for $25 million, consolidating its position as the leading startup resource platform.",
            "InnovateCorp has announced a new product line focused on enterprise automation, expanding beyond its core SaaS offerings.",
            "DigitalFlow has secured a major enterprise contract worth $10 million, marking its entry into the enterprise market.",
            "SmartTech has been named to the prestigious Inc. 5000 list of fastest-growing private companies in America.",
            "FutureSoft has revealed plans for an initial public offering, expected to value the company at over $1 billion."
        ]
        
        mock_sources = [
            "TechCrunch",
            "VentureBeat",
            "Forbes",
            "Bloomberg",
            "Reuters",
            "Business Insider",
            "The Information",
            "Axios",
            "CNBC",
            "WSJ"
        ]
        
        signals = []
        current_time = datetime.utcnow()
        
        for i in range(min(8, len(mock_headlines))):
            company = mock_companies[i % len(mock_companies)]
            headline = mock_headlines[i % len(mock_headlines)]
            content = mock_content[i % len(mock_content)]
            source = mock_sources[i % len(mock_sources)]
            
            # Add keyword matching
            if keywords:
                headline = f"{headline} {' '.join(keywords[:2])}"
            
            signal = {
                "id": f"news_{i}_{current_time.strftime('%Y%m%d')}",
                "company": company,
                "signal_type": "funding" if "funding" in headline.lower() else "product_launch" if "launch" in headline.lower() else "announcement",
                "content": f"{headline}\n\n{content}",
                "url": f"https://{source.lower().replace(' ', '')}.com/article/{i}",
                "timestamp": (current_time - timedelta(hours=i)).isoformat(),
                "engagement": {
                    "views": 1000 + i * 100,
                    "shares": 50 + i * 10,
                    "comments": 20 + i * 5
                },
                "metadata": {
                    "source": source,
                    "category": "Technology",
                    "author": f"Reporter_{i}",
                    "source": "news"
                },
                "confidence": 0.85 + (i * 0.01)
            }
            
            signals.append(signal)
        
        return signals

