"""Timezone utilities for consistent time handling across the application."""
from datetime import datetime
from zoneinfo import ZoneInfo
from app.config import Config


def get_timezone() -> ZoneInfo:
    """
    Get the configured timezone.
    
    Returns:
        ZoneInfo object for the configured timezone
    """
    return ZoneInfo(Config.TIMEZONE)


def now() -> datetime:
    """
    Get current datetime in configured timezone.
    
    Returns:
        Timezone-aware datetime object
    """
    return datetime.now(get_timezone())


def format_timestamp(dt: datetime = None, format_string: str = "%m/%d %I:%M %p") -> str:
    """
    Format a datetime as a string in the configured timezone.
    
    Args:
        dt: Datetime to format (uses now() if None)
        format_string: strftime format string
        
    Returns:
        Formatted datetime string
    """
    if dt is None:
        dt = now()
    elif dt.tzinfo is None:
        # If naive datetime, assume it's in configured timezone
        dt = dt.replace(tzinfo=get_timezone())
    
    return dt.strftime(format_string)


def to_iso_format(dt: datetime = None) -> str:
    """
    Convert datetime to ISO format string.
    
    Args:
        dt: Datetime to convert (uses now() if None)
        
    Returns:
        ISO formatted string
    """
    if dt is None:
        dt = now()
    return dt.isoformat()


def parse_datetime(date_str: str, time_str: str) -> datetime:
    """
    Parse date and time strings into a timezone-aware datetime.
    
    Args:
        date_str: Date string (YYYY-MM-DD)
        time_str: Time string (HH:MM)
        
    Returns:
        Timezone-aware datetime object
    """
    naive_dt = datetime.strptime(f"{date_str} {time_str}", "%Y-%m-%d %H:%M")
    return naive_dt.replace(tzinfo=get_timezone())
