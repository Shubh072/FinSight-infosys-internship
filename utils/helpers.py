from datetime import datetime


def format_date(dt, fmt="%Y-%m-%d %H:%M:%S"):
    """Format a datetime object to string."""
    if isinstance(dt, datetime):
        return dt.strftime(fmt)
    return str(dt)


def sanitize_input(value):
    """Strip leading/trailing whitespace from user input."""
    if isinstance(value, str):
        return value.strip()
    return value
