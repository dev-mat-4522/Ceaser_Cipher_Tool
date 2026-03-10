"""
Utility Functions for Caesar Cipher Tool
Provides helper functions and common utilities
"""

import time
import string
from functools import wraps
from typing import Callable, Any


def timing_decorator(func: Callable) -> Callable:
    """
    Decorator to measure function execution time.
    
    Args:
        func: Function to measure
        
    Returns:
        Wrapped function that returns (result, execution_time)
    """
    @wraps(func)
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        execution_time = time.time() - start_time
        return result, execution_time
    
    return wrapper


def validate_shift(shift: Any, charset_size: int) -> bool:
    """
    Validate a shift value.
    
    Args:
        shift: Shift value to validate
        charset_size: Size of character set
        
    Returns:
        True if shift is valid
    """
    try:
        shift_int = int(shift)
        return -charset_size <= shift_int <= charset_size
    except (ValueError, TypeError):
        return False


def validate_charset(charset: str) -> bool:
    """
    Validate a character set.
    
    Args:
        charset: Character set to validate
        
    Returns:
        True if charset is valid
    """
    if not isinstance(charset, str):
        return False
    
    if len(charset) == 0:
        return False
    
    if len(charset) != len(set(charset)):
        return False  # Contains duplicates
    
    return True


def validate_text(text: Any) -> bool:
    """
    Validate input text.
    
    Args:
        text: Text to validate
        
    Returns:
        True if text is valid
    """
    return isinstance(text, str) and len(text) > 0


def get_charset_info(charset: str) -> dict:
    """
    Get information about a character set.
    
    Args:
        charset: Character set to analyze
        
    Returns:
        Dictionary with charset information
    """
    return {
        "size": len(charset),
        "has_uppercase": any(c.isupper() for c in charset),
        "has_lowercase": any(c.islower() for c in charset),
        "has_digits": any(c.isdigit() for c in charset),
        "has_punctuation": any(c in string.punctuation for c in charset),
        "has_whitespace": any(c.isspace() for c in charset),
    }


def create_charset_from_options(uppercase: bool = True, lowercase: bool = True,
                               digits: bool = True, punctuation: bool = False,
                               space: bool = True) -> str:
    """
    Create a character set from options.
    
    Args:
        uppercase: Include uppercase letters
        lowercase: Include lowercase letters
        digits: Include digits
        punctuation: Include punctuation
        space: Include whitespace
        
    Returns:
        Created character set string
    """
    charset = ""
    
    if uppercase:
        charset += string.ascii_uppercase
    if lowercase:
        charset += string.ascii_lowercase
    if digits:
        charset += string.digits
    if punctuation:
        charset += string.punctuation
    if space:
        charset += " \t\n"
    
    return charset


def format_bytes(size_bytes: int) -> str:
    """
    Format bytes to human-readable format.
    
    Args:
        size_bytes: Size in bytes
        
    Returns:
        Formatted string
    """
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    
    return f"{size_bytes:.2f} TB"


def format_time(seconds: float) -> str:
    """
    Format seconds to human-readable time.
    
    Args:
        seconds: Time in seconds
        
    Returns:
        Formatted string
    """
    if seconds < 0.001:
        return f"{seconds*1000000:.2f} µs"
    elif seconds < 1:
        return f"{seconds*1000:.2f} ms"
    elif seconds < 60:
        return f"{seconds:.2f} s"
    else:
        minutes = int(seconds // 60)
        secs = seconds % 60
        return f"{minutes}m {secs:.2f}s"


def complexity_analysis(text_length: int, charset_size: int) -> dict:
    """
    Analyze complexity metrics for cipher operations.
    
    Args:
        text_length: Length of text
        charset_size: Size of character set
        
    Returns:
        Dictionary with complexity metrics
    """
    return {
        "brute_force_attempts": charset_size,
        "time_complexity": f"O({charset_size})",
        "space_complexity": f"O({text_length})",
        "text_length": text_length,
        "charset_size": charset_size,
    }


def truncate_string(text: str, max_length: int = 100, suffix: str = "...") -> str:
    """
    Truncate string to maximum length.
    
    Args:
        text: Text to truncate
        max_length: Maximum length
        suffix: Suffix to add if truncated
        
    Returns:
        Truncated string
    """
    if len(text) <= max_length:
        return text
    
    return text[:max_length - len(suffix)] + suffix


def split_text_into_chunks(text: str, chunk_size: int = 80) -> list:
    """
    Split text into chunks for display.
    
    Args:
        text: Text to split
        chunk_size: Size of each chunk
        
    Returns:
        List of text chunks
    """
    return [text[i:i+chunk_size] for i in range(0, len(text), chunk_size)]


def calculate_text_statistics(text: str) -> dict:
    """
    Calculate statistics about text.
    
    Args:
        text: Text to analyze
        
    Returns:
        Dictionary with statistics
    """
    return {
        "length": len(text),
        "word_count": len(text.split()),
        "line_count": text.count('\n') + 1,
        "unique_characters": len(set(text)),
        "uppercase_count": sum(1 for c in text if c.isupper()),
        "lowercase_count": sum(1 for c in text if c.islower()),
        "digit_count": sum(1 for c in text if c.isdigit()),
        "space_count": text.count(' '),
        "punctuation_count": sum(1 for c in text if c in string.punctuation),
    }


def is_printable(text: str) -> bool:
    """
    Check if text is printable ASCII.
    
    Args:
        text: Text to check
        
    Returns:
        True if text is printable
    """
    return all(c.isprintable() or c.isspace() for c in text)
