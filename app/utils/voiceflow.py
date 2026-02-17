"""Voiceflow compatibility utilities for handling string integers."""
from typing import Union, Annotated
from pydantic import Field, field_validator, BeforeValidator


def str_to_int(v: Union[int, str]) -> int:
    """
    Convert string or int to int.
    
    Voiceflow sends all numbers as strings, so this helper
    ensures both formats are accepted.
    
    Args:
        v: Value to convert (int or string representation of int)
        
    Returns:
        Integer value
        
    Examples:
        >>> str_to_int(10)
        10
        >>> str_to_int("10")
        10
    """
    if isinstance(v, str):
        return int(v)
    return v


# Reusable annotated type for Pydantic models
IntFromStr = Annotated[int, BeforeValidator(str_to_int)]


def query_int(value: Union[int, str]) -> int:
    """
    Convert query parameter to int (for FastAPI endpoints).
    
    Use with Query parameters in routers.
    
    Args:
        value: Query parameter value
        
    Returns:
        Integer value
        
    Example:
        max_results: Union[int, str] = Query(10)
        max_results_int = query_int(max_results)
    """
    return int(value) if isinstance(value, str) else value
