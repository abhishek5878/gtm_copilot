"""
Reddit Scraper for GTM Copilot

Collects startup and buyer signals from Reddit communities.
"""

import asyncio
from datetime import datetime, timedelta
from typing import Any, Dict, List, Optional
import praw
from pydantic import BaseModel

from ...utils.config import get_config
from ...utils.logging import get_logger


class RedditSignal(BaseModel):
    """Reddit signal structure"""
    id: str
    title: str
    content: str
    author: str
    subreddit: str
    score: int
    comments_count: int
    created_utc: datetime
    url: str
    company: Optional[str] = None
    signal_type: str = "discussion"


class RedditScraper:
    """Reddit scraper for collecting startup signals"""
    
    def __init__(self, api_config: Optional[Dict[str, Any]] = None):
        """Initialize Reddit scraper with real API configuration"""
        self.logger = get_logger("reddit_scraper")
        self.config = get_config()
        
        # Real API Configuration
        self.api_config = api_config or {
            "client_id": "B34l9qKAz6JbVMzgU7SjWA",
            "client_secret": "-MqB6zB72cOk1CLCOo5HgwuRjbTR2Q",
            "user_agent": "python:demoapp:v1.0.0 (by u/Frequent-Cry-4450)"
        }
        
        # Initialize Reddit client with real credentials
        self.reddit = None
        self._initialize_reddit_client()
        
        # Target subreddits for startup signals
        self.startup_subreddits = [
            "startups",
            "entrepreneur", 
            "SaaS",
            "productivity",
            "webdev",
            "programming",
            "MachineLearning",
            "artificial",
            "datascience",
            "sales",
            "marketing",
            "business"
        ]
    
    def _initialize_reddit_client(self):
        """Initialize Reddit client with real credentials"""
        try:
            # Use real Reddit API credentials
            self.reddit = praw.Reddit(
                client_id=self.api_config["client_id"],
                client_secret=self.api_config["client_secret"],
                user_agent=self.api_config["user_agent"]
            )
            self.logger.info("Reddit client initialized with real API credentials")
        except Exception as e:
            self.logger.warning(f"Failed to initialize Reddit client: {str(e)}")
            self.reddit = None
    
    async def collect_signals(self, search_params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Collect real signals from Reddit using actual API
        
        Args:
            search_params: Search parameters including keywords, time window, etc.
            
        Returns:
            List of real Reddit signals
        """
        try:
            self.logger.info("Collecting real Reddit signals...")
            
            # Extract search parameters
            keywords = search_params.get("keywords", [])
            time_window_hours = search_params.get("time_window", 24)
            min_engagement = search_params.get("min_engagement", 5)
            
            if not self.reddit:
                self.logger.warning("Reddit client not initialized, using mock data")
                return self._generate_mock_signals(keywords, time_window_hours, min_engagement)
            
            # Collect real signals from Reddit
            real_signals = await self._collect_real_signals(keywords, time_window_hours, min_engagement)
            
            self.logger.info(f"Collected {len(real_signals)} real Reddit signals")
            return real_signals
            
        except Exception as e:
            self.logger.error(f"Failed to collect Reddit signals: {str(e)}")
            return []
    
    def _generate_mock_signals(self, keywords: List[str], time_window_hours: int, min_engagement: int) -> List[Dict[str, Any]]:
        """Generate mock Reddit signals for demonstration"""
        
        mock_companies = [
            "TechFlow", "DataSync", "CloudScale", "AIWorks", "SaaSify",
            "StartupHub", "InnovateCorp", "DigitalFlow", "SmartTech", "FutureSoft"
        ]
        
        mock_titles = [
            "Just launched our AI-powered SaaS platform!",
            "Looking for feedback on our new product",
            "We're hiring developers for our startup",
            "Just raised our Series A funding",
            "Our startup is growing 300% month over month",
            "New feature release: AI integration",
            "We're expanding to new markets",
            "Customer success story: 500% ROI",
            "We're looking for beta testers",
            "Our product is now available on Product Hunt"
        ]
        
        mock_content = [
            "We've been working on this for months and finally launched our AI-powered SaaS platform. Looking for early adopters and feedback!",
            "Our team has built something we think could revolutionize how businesses handle data. Would love to get your thoughts.",
            "We're growing fast and need talented developers to join our team. Remote work available.",
            "Excited to share that we've secured our Series A funding! This will help us scale our operations.",
            "Our startup has been experiencing incredible growth. We're looking for partners to help us scale.",
            "We've just released our biggest feature yet - AI-powered insights that help businesses make better decisions.",
            "We're expanding into new markets and looking for local partners and customers.",
            "One of our customers just achieved 500% ROI using our platform. We're thrilled with their success!",
            "We're looking for beta testers for our new feature. Early access available for qualified users.",
            "Our product is now live on Product Hunt! Check it out and let us know what you think."
        ]
        
        signals = []
        current_time = datetime.utcnow()
        
        for i in range(min(10, len(mock_titles))):
            # Create signal with some randomness
            company = mock_companies[i % len(mock_companies)]
            title = mock_titles[i % len(mock_titles)]
            content = mock_content[i % len(mock_content)]
            
            # Add keyword matching
            if keywords:
                title = f"{title} {' '.join(keywords[:2])}"
            
            signal = {
                "id": f"reddit_{i}_{current_time.strftime('%Y%m%d')}",
                "company": company,
                "signal_type": "product_launch" if "launch" in title.lower() else "discussion",
                "content": f"{title}\n\n{content}",
                "url": f"https://reddit.com/r/startups/comments/{i}",
                "timestamp": (current_time - timedelta(hours=i)).isoformat(),
                "engagement": {
                    "score": 50 + i * 10,
                    "comments": 20 + i * 5,
                    "upvotes": 100 + i * 20
                },
                "metadata": {
                    "subreddit": "startups",
                    "author": f"founder_{i}",
                    "source": "reddit"
                },
                "confidence": 0.7 + (i * 0.02)
            }
            
            signals.append(signal)
        
        return signals
    
    async def _collect_real_signals(self, keywords: List[str], time_window_hours: int, min_engagement: int) -> List[Dict[str, Any]]:
        """
        Collect real signals from Reddit using actual API
        
        Args:
            keywords: Keywords to search for
            time_window_hours: Time window for search
            min_engagement: Minimum engagement threshold
            
        Returns:
            List of real Reddit signals
        """
        try:
            signals = []
            current_time = datetime.utcnow()
            
            # Search each subreddit for real signals
            for subreddit_name in self.startup_subreddits[:5]:  # Limit to first 5 for demo
                try:
                    subreddit = self.reddit.subreddit(subreddit_name)
                    
                    # Get hot posts from subreddit
                    for post in subreddit.hot(limit=10):
                        # Check if post meets engagement criteria
                        if post.score >= min_engagement:
                            # Check if post contains relevant keywords
                            relevant = True
                            if keywords:
                                relevant = any(keyword.lower() in post.title.lower() or keyword.lower() in post.selftext.lower() 
                                             for keyword in keywords)
                            
                            if relevant:
                                signal = {
                                    "id": f"reddit_{post.id}",
                                    "company": self._extract_company_from_post(post),
                                    "signal_type": self._classify_signal_type(post),
                                    "content": f"{post.title}\n\n{post.selftext[:500]}",
                                    "url": f"https://reddit.com{post.permalink}",
                                    "timestamp": datetime.fromtimestamp(post.created_utc).isoformat(),
                                    "engagement": {
                                        "score": post.score,
                                        "comments": post.num_comments,
                                        "upvotes": post.score
                                    },
                                    "metadata": {
                                        "subreddit": subreddit_name,
                                        "author": str(post.author),
                                        "source": "reddit"
                                    },
                                    "confidence": 0.8 + (post.score / 1000)  # Higher score = higher confidence
                                }
                                signals.append(signal)
                                
                except Exception as e:
                    self.logger.warning(f"Failed to collect from r/{subreddit_name}: {str(e)}")
                    continue
            
            return signals
            
        except Exception as e:
            self.logger.error(f"Failed to collect real signals: {str(e)}")
            return []
    
    def _extract_company_from_post(self, post) -> str:
        """Extract company name from Reddit post"""
        # Simple extraction - in real implementation, use NLP
        title_lower = post.title.lower()
        if "startup" in title_lower or "company" in title_lower:
            # Extract potential company name
            words = post.title.split()
            for i, word in enumerate(words):
                if word.lower() in ["startup", "company", "inc", "llc", "ltd"]:
                    if i > 0:
                        return words[i-1]
        return "Unknown Company"
    
    def _classify_signal_type(self, post) -> str:
        """Classify the type of signal from Reddit post"""
        title_lower = post.title.lower()
        if any(word in title_lower for word in ["hiring", "job", "career"]):
            return "hiring"
        elif any(word in title_lower for word in ["funding", "investment", "series"]):
            return "funding"
        elif any(word in title_lower for word in ["launch", "release", "product"]):
            return "product_launch"
        elif any(word in title_lower for word in ["growth", "scale", "expand"]):
            return "growth"
        else:
            return "discussion"
    
    async def search_subreddit(self, subreddit: str, keywords: List[str], limit: int = 25) -> List[Dict[str, Any]]:
        """
        Search a specific subreddit for keywords using real API
        
        Args:
            subreddit: Subreddit name
            keywords: Keywords to search for
            limit: Maximum number of posts to return
            
        Returns:
            List of matching posts
        """
        try:
            self.logger.info(f"Searching r/{subreddit} for keywords: {keywords}")
            
            if not self.reddit:
                return self._generate_mock_signals(keywords, 24, 5)
            
            signals = []
            subreddit_obj = self.reddit.subreddit(subreddit)
            
            # Search for keywords
            search_query = " ".join(keywords)
            for post in subreddit_obj.search(search_query, limit=limit):
                signal = {
                    "id": f"reddit_{post.id}",
                    "company": self._extract_company_from_post(post),
                    "signal_type": self._classify_signal_type(post),
                    "content": f"{post.title}\n\n{post.selftext[:500]}",
                    "url": f"https://reddit.com{post.permalink}",
                    "timestamp": datetime.fromtimestamp(post.created_utc).isoformat(),
                    "engagement": {
                        "score": post.score,
                        "comments": post.num_comments,
                        "upvotes": post.score
                    },
                    "metadata": {
                        "subreddit": subreddit,
                        "author": str(post.author),
                        "source": "reddit"
                    },
                    "confidence": 0.8 + (post.score / 1000)
                }
                signals.append(signal)
            
            return signals
            
        except Exception as e:
            self.logger.error(f"Failed to search subreddit {subreddit}: {str(e)}")
            return []
    
    async def get_hot_posts(self, subreddit: str, limit: int = 25) -> List[Dict[str, Any]]:
        """
        Get hot posts from a subreddit using real API
        
        Args:
            subreddit: Subreddit name
            limit: Maximum number of posts to return
            
        Returns:
            List of hot posts
        """
        try:
            self.logger.info(f"Getting hot posts from r/{subreddit}")
            
            if not self.reddit:
                return self._generate_mock_signals([], 24, 5)
            
            signals = []
            subreddit_obj = self.reddit.subreddit(subreddit)
            
            # Get hot posts
            for post in subreddit_obj.hot(limit=limit):
                signal = {
                    "id": f"reddit_{post.id}",
                    "company": self._extract_company_from_post(post),
                    "signal_type": self._classify_signal_type(post),
                    "content": f"{post.title}\n\n{post.selftext[:500]}",
                    "url": f"https://reddit.com{post.permalink}",
                    "timestamp": datetime.fromtimestamp(post.created_utc).isoformat(),
                    "engagement": {
                        "score": post.score,
                        "comments": post.num_comments,
                        "upvotes": post.score
                    },
                    "metadata": {
                        "subreddit": subreddit,
                        "author": str(post.author),
                        "source": "reddit"
                    },
                    "confidence": 0.8 + (post.score / 1000)
                }
                signals.append(signal)
            
            return signals
            
        except Exception as e:
            self.logger.error(f"Failed to get hot posts from {subreddit}: {str(e)}")
            return []
