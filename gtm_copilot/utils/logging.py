"""
Logging utilities for GTM Copilot

Provides structured logging with different levels and output formats.
"""

import logging
import sys
from typing import Optional
from pathlib import Path

from .config import get_config


def setup_logging(
    level: Optional[str] = None,
    log_file: Optional[str] = None,
    log_format: Optional[str] = None
) -> None:
    """
    Setup logging configuration
    
    Args:
        level: Logging level (DEBUG, INFO, WARNING, ERROR, CRITICAL)
        log_file: Path to log file
        log_format: Log message format
    """
    config = get_config()
    
    # Use provided values or defaults from config
    level = level or config.log_level
    log_file = log_file or config.log_file
    log_format = log_format or config.log_format
    
    # Convert string level to logging constant
    numeric_level = getattr(logging, level.upper(), logging.INFO)
    
    # Create formatter
    formatter = logging.Formatter(log_format)
    
    # Setup root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(numeric_level)
    
    # Clear existing handlers
    root_logger.handlers.clear()
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(numeric_level)
    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)
    
    # File handler (if specified)
    if log_file:
        # Create log directory if it doesn't exist
        log_path = Path(log_file)
        log_path.parent.mkdir(parents=True, exist_ok=True)
        
        file_handler = logging.FileHandler(log_file)
        file_handler.setLevel(numeric_level)
        file_handler.setFormatter(formatter)
        root_logger.addHandler(file_handler)


def get_logger(name: str) -> logging.Logger:
    """
    Get a logger instance with the specified name
    
    Args:
        name: Logger name (usually module or class name)
        
    Returns:
        Configured logger instance
    """
    return logging.getLogger(name)


class StructuredLogger:
    """Structured logger for GTM Copilot with additional context"""
    
    def __init__(self, name: str, context: Optional[dict] = None):
        """
        Initialize structured logger
        
        Args:
            name: Logger name
            context: Additional context to include in all log messages
        """
        self.logger = get_logger(name)
        self.context = context or {}
    
    def _format_message(self, message: str, **kwargs) -> str:
        """Format message with context and additional fields"""
        # Merge context with additional fields
        fields = {**self.context, **kwargs}
        
        if fields:
            # Convert fields to string representation
            field_str = " ".join([f"{k}={v}" for k, v in fields.items()])
            return f"{message} | {field_str}"
        
        return message
    
    def debug(self, message: str, **kwargs):
        """Log debug message"""
        formatted_message = self._format_message(message, **kwargs)
        self.logger.debug(formatted_message)
    
    def info(self, message: str, **kwargs):
        """Log info message"""
        formatted_message = self._format_message(message, **kwargs)
        self.logger.info(formatted_message)
    
    def warning(self, message: str, **kwargs):
        """Log warning message"""
        formatted_message = self._format_message(message, **kwargs)
        self.logger.warning(formatted_message)
    
    def error(self, message: str, **kwargs):
        """Log error message"""
        formatted_message = self._format_message(message, **kwargs)
        self.logger.error(formatted_message)
    
    def critical(self, message: str, **kwargs):
        """Log critical message"""
        formatted_message = self._format_message(message, **kwargs)
        self.logger.critical(formatted_message)
    
    def exception(self, message: str, **kwargs):
        """Log exception with traceback"""
        formatted_message = self._format_message(message, **kwargs)
        self.logger.exception(formatted_message)


class PerformanceLogger:
    """Specialized logger for performance metrics"""
    
    def __init__(self, name: str = "performance"):
        """Initialize performance logger"""
        self.logger = get_logger(name)
    
    def log_execution_time(self, operation: str, duration: float, **kwargs):
        """Log execution time for an operation"""
        self.logger.info(
            f"Execution time for {operation}: {duration:.3f}s",
            operation=operation,
            duration=duration,
            **kwargs
        )
    
    def log_token_usage(self, model: str, prompt_tokens: int, completion_tokens: int, **kwargs):
        """Log token usage for LLM calls"""
        total_tokens = prompt_tokens + completion_tokens
        self.logger.info(
            f"Token usage for {model}: {total_tokens} (prompt: {prompt_tokens}, completion: {completion_tokens})",
            model=model,
            prompt_tokens=prompt_tokens,
            completion_tokens=completion_tokens,
            total_tokens=total_tokens,
            **kwargs
        )
    
    def log_cost(self, model: str, cost: float, **kwargs):
        """Log cost for API calls"""
        self.logger.info(
            f"Cost for {model}: ${cost:.4f}",
            model=model,
            cost=cost,
            **kwargs
        )
    
    def log_rag_usage(self, query: str, documents_found: int, search_time: float, **kwargs):
        """Log RAG system usage"""
        self.logger.info(
            f"RAG search for '{query}': {documents_found} documents in {search_time:.3f}s",
            query=query,
            documents_found=documents_found,
            search_time=search_time,
            **kwargs
        )


# Initialize logging on module import
setup_logging()

