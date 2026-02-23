"""
Utility helper functions
"""
import uuid
import re
import hashlib
from datetime import datetime
from typing import Optional
import logging

logger = logging.getLogger(__name__)

def generate_session_id() -> str:
    """
    Generate a unique session ID
    
    Returns:
        Unique session identifier
    """
    return f"session_{uuid.uuid4().hex[:16]}_{int(datetime.now().timestamp())}"

def validate_message(message: str) -> bool:
    """
    Validate chat message content
    
    Args:
        message: Message to validate
        
    Returns:
        True if valid, False otherwise
    """
    if not message or not isinstance(message, str):
        return False
    
    # Check length
    if len(message.strip()) < 1 or len(message) > 1000:
        return False
    
    # Check for harmful content
    harmful_patterns = [
        r'<[^>]*script',
        r'javascript:',
        r'onload=',
        r'onclick=',
        r'onerror=',
        r'data:text/html',
        r'vbscript:'
    ]
    
    for pattern in harmful_patterns:
        if re.search(pattern, message, re.IGNORECASE):
            logger.warning(f"Harmful pattern detected in message: {pattern}")
            return False
    
    return True

def truncate_text(text: str, max_length: int = 100) -> str:
    """
    Truncate text to specified length
    
    Args:
        text: Text to truncate
        max_length: Maximum length
        
    Returns:
        Truncated text
    """
    if len(text) <= max_length:
        return text
    return text[:max_length-3] + "..."

def create_content_hash(content: str) -> str:
    """
    Create MD5 hash of content
    
    Args:
        content: Content to hash
        
    Returns:
        MD5 hash string
    """
    return hashlib.md5(content.encode()).hexdigest()

def sanitize_input(text: str) -> str:
    """
    Sanitize user input
    
    Args:
        text: Input text
        
    Returns:
        Sanitized text
    """
    # Remove extra whitespace
    text = ' '.join(text.split())
    
    # Remove any HTML tags
    text = re.sub(r'<[^>]+>', '', text)
    
    # Escape special characters
    text = text.replace('&', '&amp;')
    text = text.replace('<', '&lt;')
    text = text.replace('>', '&gt;')
    text = text.replace('"', '&quot;')
    text = text.replace("'", '&#39;')
    
    return text

def format_timestamp(timestamp: datetime, format: str = "%Y-%m-%d %H:%M:%S") -> str:
    """
    Format timestamp for display
    
    Args:
        timestamp: Datetime object
        format: Format string
        
    Returns:
        Formatted timestamp string
    """
    return timestamp.strftime(format)

def extract_keywords(text: str, limit: int = 5) -> List[str]:
    """
    Simple keyword extraction (for analytics)
    
    Args:
        text: Input text
        limit: Maximum number of keywords
        
    Returns:
        List of keywords
    """
    # Simple implementation - split and filter common words
    stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
                  'is', 'are', 'was', 'were', 'will', 'would', 'could', 'should'}
    
    words = re.findall(r'\b[a-zA-Z]{3,}\b', text.lower())
    filtered = [w for w in words if w not in stop_words]
    
    # Count frequencies
    word_freq = {}
    for word in filtered:
        word_freq[word] = word_freq.get(word, 0) + 1
    
    # Sort by frequency and return top keywords
    sorted_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)
    return [word for word, _ in sorted_words[:limit]]