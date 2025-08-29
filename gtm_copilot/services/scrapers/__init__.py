"""
Web scrapers for GTM Copilot

Provides scrapers for various data sources including Reddit, GitHub, job boards, and news.
"""

from .reddit_scraper import RedditScraper
from .github_scraper import GitHubScraper
from .job_scraper import JobScraper
from .news_scraper import NewsScraper

__all__ = [
    "RedditScraper",
    "GitHubScraper", 
    "JobScraper",
    "NewsScraper",
]

