"""
Input validation utilities to prevent injection attacks and data corruption.
"""

import re
from typing import List


def validate_sector_name(sector: str) -> bool:
    """
    Validate sector name to prevent injection attacks.
    Only allows alphanumeric characters, spaces, and hyphens.
    
    Args:
        sector (str): Sector name to validate
        
    Returns:
        bool: True if valid, False otherwise
    """
    if not sector or len(sector) > 100:
        return False
    
    # Allow only alphanumeric, spaces, and hyphens
    pattern = r'^[a-zA-Z0-9\s\-]+$'
    return bool(re.match(pattern, sector.strip()))


def sanitize_input(user_input: str, max_length: int = 500) -> str:
    """
    Sanitize user input by removing potentially harmful characters.
    
    Args:
        user_input (str): User input to sanitize
        max_length (int): Maximum allowed length
        
    Returns:
        str: Sanitized input
    """
    if not user_input:
        return ""
    
    # Truncate to max length
    sanitized = user_input[:max_length]
    
    # Remove special characters but keep spaces and basic punctuation
    sanitized = re.sub(r'[^\w\s\-.,;:]', '', sanitized)
    
    return sanitized.strip()


def validate_email(email: str) -> bool:
    """
    Basic email validation.
    
    Args:
        email (str): Email to validate
        
    Returns:
        bool: True if valid email format, False otherwise
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.match(pattern, email))


def validate_page_number(page: int, max_page: int = 1000) -> bool:
    """
    Validate pagination parameters.
    
    Args:
        page (int): Page number
        max_page (int): Maximum allowed page number
        
    Returns:
        bool: True if valid, False otherwise
    """
    return isinstance(page, int) and 1 <= page <= max_page
