import re

# SRS FR-07: Deterministic emergency-keyword rules across all 4 languages.
# Runs independently of AI models and the database.
_EMERGENCY_PATTERNS: tuple[re.Pattern[str], ...] = (
    # English
    re.compile(
        r"\b(kill me|going to die|in immediate danger|bleeding badly|right now he is|"
        r"locked me in|choking me|suicide|end my life|hurt myself)\b",
        re.IGNORECASE,
    ),
    # Amharic (Ethiopic script)
    re.compile(r"(አሁን አደጋ|ሊገድለኝ|እየደማሁ|ራሴን ላጠፋ|ድረሱልኝ)"),
    # Afaan Oromoo
    re.compile(r"\b(balaa cimaa|na ajjeesuuf|dhiiga|of ajjeesuu)\b", re.IGNORECASE),
    # Tigrinya (Ethiopic script)
    re.compile(r"(ሕጂ ሓደጋ|ክቐትለኒ|ነብሰይ ከጥፍእ|ርድኡኒ)"),
)


def matches_emergency_rule(text: str) -> bool:
    """Return True if deterministic emergency phrases match in any supported language."""
    if not text or not text.strip():
        return False
    return any(pattern.search(text) for pattern in _EMERGENCY_PATTERNS)
