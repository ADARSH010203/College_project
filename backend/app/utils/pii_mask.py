import re

def mask_pii(text: str) -> str:
    """
    Simple PII masking utility
    Masks common PII patterns like phone numbers, email addresses, SSNs, etc.
    """
    if not text:
        return text
    
    # Mask phone numbers (various formats)
    text = re.sub(r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b', '[PHONE_MASKED]', text)
    
    # Mask email addresses
    text = re.sub(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b', '[EMAIL_MASKED]', text)
    
    # Mask SSNs (US)
    text = re.sub(r'\b\d{3}-\d{2}-\d{4}\b', '[SSN_MASKED]', text)
    
    # Mask credit card numbers (simple pattern)
    text = re.sub(r'\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b', '[CC_MASKED]', text)
    
    # Mask dates (MM/DD/YYYY or YYYY-MM-DD)
    text = re.sub(r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b', '[DATE_MASKED]', text)
    
    return text