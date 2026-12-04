import re

# SRS FR-52: Minimise text before any external model provider call.
_PHONE_RE = re.compile(r"(\+?\d[\d\s\-]{6,}\d)")
_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_ID_NUMBER_RE = re.compile(r"\b\d{6,}\b")


def strip_identifying_tokens(text: str) -> str:
    """Remove phone numbers, emails, and long numeric identifiers from user queries (FR-52)."""
    sanitized = _EMAIL_RE.sub("[REDACTED_EMAIL]", text)
    sanitized = _PHONE_RE.sub("[REDACTED_PHONE]", sanitized)
    sanitized = _ID_NUMBER_RE.sub("[REDACTED_ID]", sanitized)
    return sanitized.strip()
