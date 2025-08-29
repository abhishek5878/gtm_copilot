"""
Configuration management for GTM Copilot

Centralized configuration handling with environment variable support.
"""

import os
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class GTMConfig(BaseModel):
    """GTM Copilot configuration"""
    
    # API Keys
    openai_api_key: Optional[str] = Field(default=None, description="OpenAI API key")
    anthropic_api_key: Optional[str] = Field(default=None, description="Anthropic API key")
    
    # RAG Configuration
    enable_rag: bool = Field(default=True, description="Enable RAG enhancement")
    rag_threshold: float = Field(default=0.7, description="RAG similarity threshold")
    vector_store_path: str = Field(default="data/vector_store", description="Vector store path")
    
    # Model Configuration
    default_model: str = Field(default="gpt-4", description="Default LLM model")
    embedding_model: str = Field(default="text-embedding-ada-002", description="Embedding model")
    max_tokens: int = Field(default=4000, description="Maximum tokens per request")
    temperature: float = Field(default=0.1, description="Model temperature")
    
    # Performance Configuration
    cache_ttl: int = Field(default=3600, description="Cache TTL in seconds")
    max_retries: int = Field(default=3, description="Maximum retry attempts")
    timeout_seconds: int = Field(default=30, description="Request timeout")
    
    # Logging Configuration
    log_level: str = Field(default="INFO", description="Logging level")
    log_format: str = Field(default="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
    log_file: Optional[str] = Field(default=None, description="Log file path")
    
    # Data Sources
    data_sources: List[str] = Field(
        default=["reddit", "github", "jobs", "news", "linkedin", "twitter"],
        description="Available data sources"
    )
    
    # Enrichment Services
    enrichment_services: List[str] = Field(
        default=["apollo", "clearbit", "linkedin"],
        description="Available enrichment services"
    )
    
    # Rate Limits
    rate_limit_requests_per_minute: int = Field(default=60, description="Rate limit per minute")
    rate_limit_requests_per_hour: int = Field(default=1000, description="Rate limit per hour")
    
    # Feature Flags
    enable_signal_collection: bool = Field(default=True, description="Enable signal collection")
    enable_lead_generation: bool = Field(default=True, description="Enable lead generation")
    enable_simulation: bool = Field(default=True, description="Enable GTM simulation")
    enable_messaging: bool = Field(default=True, description="Enable messaging generation")
    enable_analytics: bool = Field(default=True, description="Enable analytics")
    
    # Database Configuration
    database_url: Optional[str] = Field(default=None, description="Database connection URL")
    redis_url: Optional[str] = Field(default=None, description="Redis connection URL")
    
    # Monitoring
    enable_monitoring: bool = Field(default=True, description="Enable performance monitoring")
    metrics_port: int = Field(default=8000, description="Metrics server port")
    
    class Config:
        env_prefix = "GTM_"
        case_sensitive = False


# Global config instance
_config: Optional[GTMConfig] = None


def get_config() -> GTMConfig:
    """Get the global configuration instance"""
    global _config
    
    if _config is None:
        _config = GTMConfig(
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            anthropic_api_key=os.getenv("ANTHROPIC_API_KEY"),
            database_url=os.getenv("DATABASE_URL"),
            redis_url=os.getenv("REDIS_URL"),
            log_file=os.getenv("LOG_FILE"),
        )
    
    return _config


def update_config(**kwargs) -> GTMConfig:
    """Update configuration with new values"""
    global _config
    
    if _config is None:
        _config = get_config()
    
    # Update with new values
    for key, value in kwargs.items():
        if hasattr(_config, key):
            setattr(_config, key, value)
    
    return _config


def load_config_from_file(file_path: str) -> GTMConfig:
    """Load configuration from a file"""
    import json
    
    try:
        with open(file_path, 'r') as f:
            config_data = json.load(f)
        
        return update_config(**config_data)
        
    except Exception as e:
        raise ValueError(f"Failed to load config from {file_path}: {str(e)}")


def save_config_to_file(file_path: str, config: Optional[GTMConfig] = None) -> None:
    """Save configuration to a file"""
    import json
    
    if config is None:
        config = get_config()
    
    try:
        with open(file_path, 'w') as f:
            json.dump(config.dict(), f, indent=2)
            
    except Exception as e:
        raise ValueError(f"Failed to save config to {file_path}: {str(e)}")


def validate_config(config: Optional[GTMConfig] = None) -> bool:
    """Validate configuration"""
    if config is None:
        config = get_config()
    
    # Check required API keys
    if not config.openai_api_key:
        raise ValueError("OpenAI API key is required")
    
    # Check data directories
    if not os.path.exists(config.vector_store_path):
        os.makedirs(config.vector_store_path, exist_ok=True)
    
    # Validate numeric values
    if config.rag_threshold < 0 or config.rag_threshold > 1:
        raise ValueError("RAG threshold must be between 0 and 1")
    
    if config.temperature < 0 or config.temperature > 2:
        raise ValueError("Temperature must be between 0 and 2")
    
    if config.max_tokens <= 0:
        raise ValueError("Max tokens must be positive")
    
    return True

