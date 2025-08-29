"""
Decorators for GTM Copilot

Provides retry logic, performance monitoring, and caching decorators.
"""

import asyncio
import functools
import time
from typing import Any, Callable, Dict, Optional, Type, Union
from datetime import datetime, timedelta

from .logging import get_logger, PerformanceLogger


def retry(
    max_retries: int = 3,
    backoff_factor: float = 2.0,
    exceptions: Union[Type[Exception], tuple] = Exception,
    logger_name: Optional[str] = None
):
    """
    Retry decorator with exponential backoff
    
    Args:
        max_retries: Maximum number of retry attempts
        backoff_factor: Multiplier for backoff delay
        exceptions: Exception types to retry on
        logger_name: Logger name for retry messages
    """
    def decorator(func: Callable) -> Callable:
        logger = get_logger(logger_name or f"{func.__module__}.{func.__name__}")
        
        @functools.wraps(func)
        async def async_wrapper(*args, **kwargs):
            last_exception = None
            
            for attempt in range(max_retries + 1):
                try:
                    return await func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    
                    if attempt == max_retries:
                        logger.error(f"Function {func.__name__} failed after {max_retries} retries: {str(e)}")
                        raise
                    
                    # Calculate delay with exponential backoff
                    delay = backoff_factor ** attempt
                    logger.warning(f"Function {func.__name__} failed (attempt {attempt + 1}/{max_retries + 1}): {str(e)}. Retrying in {delay}s...")
                    
                    await asyncio.sleep(delay)
            
            # This should never be reached, but just in case
            raise last_exception
        
        @functools.wraps(func)
        def sync_wrapper(*args, **kwargs):
            last_exception = None
            
            for attempt in range(max_retries + 1):
                try:
                    return func(*args, **kwargs)
                except exceptions as e:
                    last_exception = e
                    
                    if attempt == max_retries:
                        logger.error(f"Function {func.__name__} failed after {max_retries} retries: {str(e)}")
                        raise
                    
                    # Calculate delay with exponential backoff
                    delay = backoff_factor ** attempt
                    logger.warning(f"Function {func.__name__} failed (attempt {attempt + 1}/{max_retries + 1}): {str(e)}. Retrying in {delay}s...")
                    
                    time.sleep(delay)
            
            # This should never be reached, but just in case
            raise last_exception
        
        # Return appropriate wrapper based on function type
        if asyncio.iscoroutinefunction(func):
            return async_wrapper
        else:
            return sync_wrapper
    
    return decorator


def monitor_performance(logger_name: Optional[str] = None):
    """
    Performance monitoring decorator
    
    Args:
        logger_name: Logger name for performance messages
    """
    def decorator(func: Callable) -> Callable:
        logger = get_logger(logger_name or f"{func.__module__}.{func.__name__}")
        perf_logger = PerformanceLogger(logger_name or "performance")
        
        @functools.wraps(func)
        async def async_wrapper(*args, **kwargs):
            start_time = time.time()
            
            try:
                result = await func(*args, **kwargs)
                duration = time.time() - start_time
                
                perf_logger.log_execution_time(
                    operation=func.__name__,
                    duration=duration,
                    success=True
                )
                
                return result
            except Exception as e:
                duration = time.time() - start_time
                
                perf_logger.log_execution_time(
                    operation=func.__name__,
                    duration=duration,
                    success=False,
                    error=str(e)
                )
                
                raise
        
        @functools.wraps(func)
        def sync_wrapper(*args, **kwargs):
            start_time = time.time()
            
            try:
                result = func(*args, **kwargs)
                duration = time.time() - start_time
                
                perf_logger.log_execution_time(
                    operation=func.__name__,
                    duration=duration,
                    success=True
                )
                
                return result
            except Exception as e:
                duration = time.time() - start_time
                
                perf_logger.log_execution_time(
                    operation=func.__name__,
                    duration=duration,
                    success=False,
                    error=str(e)
                )
                
                raise
        
        # Return appropriate wrapper based on function type
        if asyncio.iscoroutinefunction(func):
            return async_wrapper
        else:
            return sync_wrapper
    
    return decorator


def cache_result(ttl: int = 3600, key_func: Optional[Callable] = None):
    """
    Caching decorator with TTL
    
    Args:
        ttl: Time to live in seconds
        key_func: Function to generate cache key from arguments
    """
    # Simple in-memory cache (in production, use Redis or similar)
    _cache: Dict[str, Dict[str, Any]] = {}
    
    def decorator(func: Callable) -> Callable:
        logger = get_logger(f"{func.__module__}.{func.__name__}")
        
        def generate_key(*args, **kwargs) -> str:
            if key_func:
                return key_func(*args, **kwargs)
            
            # Simple key generation from function name and arguments
            key_parts = [func.__name__]
            
            # Add args (skip self for methods)
            if args and hasattr(args[0], '__class__'):
                key_parts.extend([str(arg) for arg in args[1:]])
            else:
                key_parts.extend([str(arg) for arg in args])
            
            # Add kwargs
            for key, value in sorted(kwargs.items()):
                key_parts.append(f"{key}={value}")
            
            return "|".join(key_parts)
        
        @functools.wraps(func)
        async def async_wrapper(*args, **kwargs):
            cache_key = generate_key(*args, **kwargs)
            
            # Check cache
            if cache_key in _cache:
                cache_entry = _cache[cache_key]
                if datetime.utcnow() < cache_entry["expires_at"]:
                    logger.debug(f"Cache hit for {func.__name__}")
                    return cache_entry["result"]
                else:
                    # Remove expired entry
                    del _cache[cache_key]
            
            # Execute function
            result = await func(*args, **kwargs)
            
            # Cache result
            _cache[cache_key] = {
                "result": result,
                "expires_at": datetime.utcnow() + timedelta(seconds=ttl)
            }
            
            logger.debug(f"Cached result for {func.__name__} (TTL: {ttl}s)")
            return result
        
        @functools.wraps(func)
        def sync_wrapper(*args, **kwargs):
            cache_key = generate_key(*args, **kwargs)
            
            # Check cache
            if cache_key in _cache:
                cache_entry = _cache[cache_key]
                if datetime.utcnow() < cache_entry["expires_at"]:
                    logger.debug(f"Cache hit for {func.__name__}")
                    return cache_entry["result"]
                else:
                    # Remove expired entry
                    del _cache[cache_key]
            
            # Execute function
            result = func(*args, **kwargs)
            
            # Cache result
            _cache[cache_key] = {
                "result": result,
                "expires_at": datetime.utcnow() + timedelta(seconds=ttl)
            }
            
            logger.debug(f"Cached result for {func.__name__} (TTL: {ttl}s)")
            return result
        
        # Return appropriate wrapper based on function type
        if asyncio.iscoroutinefunction(func):
            return async_wrapper
        else:
            return sync_wrapper
    
    return decorator


def rate_limit(max_calls: int, time_window: int = 60):
    """
    Rate limiting decorator
    
    Args:
        max_calls: Maximum number of calls allowed
        time_window: Time window in seconds
    """
    # Simple in-memory rate limiting (in production, use Redis or similar)
    _call_history: Dict[str, list] = {}
    
    def decorator(func: Callable) -> Callable:
        logger = get_logger(f"{func.__module__}.{func.__name__}")
        
        @functools.wraps(func)
        async def async_wrapper(*args, **kwargs):
            func_key = f"{func.__module__}.{func.__name__}"
            now = datetime.utcnow()
            
            # Initialize call history for this function
            if func_key not in _call_history:
                _call_history[func_key] = []
            
            # Remove old calls outside the time window
            _call_history[func_key] = [
                call_time for call_time in _call_history[func_key]
                if now - call_time < timedelta(seconds=time_window)
            ]
            
            # Check if we're within rate limit
            if len(_call_history[func_key]) >= max_calls:
                oldest_call = _call_history[func_key][0]
                wait_time = time_window - (now - oldest_call).total_seconds()
                
                logger.warning(f"Rate limit exceeded for {func.__name__}. Waiting {wait_time:.1f}s...")
                await asyncio.sleep(wait_time)
            
            # Add current call to history
            _call_history[func_key].append(now)
            
            return await func(*args, **kwargs)
        
        @functools.wraps(func)
        def sync_wrapper(*args, **kwargs):
            func_key = f"{func.__module__}.{func.__name__}"
            now = datetime.utcnow()
            
            # Initialize call history for this function
            if func_key not in _call_history:
                _call_history[func_key] = []
            
            # Remove old calls outside the time window
            _call_history[func_key] = [
                call_time for call_time in _call_history[func_key]
                if now - call_time < timedelta(seconds=time_window)
            ]
            
            # Check if we're within rate limit
            if len(_call_history[func_key]) >= max_calls:
                oldest_call = _call_history[func_key][0]
                wait_time = time_window - (now - oldest_call).total_seconds()
                
                logger.warning(f"Rate limit exceeded for {func.__name__}. Waiting {wait_time:.1f}s...")
                time.sleep(wait_time)
            
            # Add current call to history
            _call_history[func_key].append(now)
            
            return func(*args, **kwargs)
        
        # Return appropriate wrapper based on function type
        if asyncio.iscoroutinefunction(func):
            return async_wrapper
        else:
            return sync_wrapper
    
    return decorator


def validate_input(validation_func: Callable):
    """
    Input validation decorator
    
    Args:
        validation_func: Function to validate input arguments
    """
    def decorator(func: Callable) -> Callable:
        logger = get_logger(f"{func.__module__}.{func.__name__}")
        
        @functools.wraps(func)
        async def async_wrapper(*args, **kwargs):
            try:
                validation_func(*args, **kwargs)
            except Exception as e:
                logger.error(f"Input validation failed for {func.__name__}: {str(e)}")
                raise
            
            return await func(*args, **kwargs)
        
        @functools.wraps(func)
        def sync_wrapper(*args, **kwargs):
            try:
                validation_func(*args, **kwargs)
            except Exception as e:
                logger.error(f"Input validation failed for {func.__name__}: {str(e)}")
                raise
            
            return func(*args, **kwargs)
        
        # Return appropriate wrapper based on function type
        if asyncio.iscoroutinefunction(func):
            return async_wrapper
        else:
            return sync_wrapper
    
    return decorator

