import logging
import re

# NFR-18: Never log referral payloads, phone numbers, free text, prompts, answer text, or tokens.
_PHONE_RE = re.compile(r"(\+?\d[\d\s\-]{6,}\d)")
_PROHIBITED_KEYS = ("prompt", "answer_text", "narrative", "phone", "token", "secret", "password")


class SafeRedactionFilter(logging.Filter):
    """Redact potential phone numbers and sensitive fields from operational logs (NFR-18)."""

    def filter(self, record: logging.LogRecord) -> bool:
        message = str(record.getMessage())
        message = _PHONE_RE.sub("[REDACTED_NUMBER]", message)
        for key in _PROHIBITED_KEYS:
            if f"{key}=" in message.lower():
                message = re.sub(
                    rf"(?i)({key}\s*=\s*)(\S+)",
                    r"\1[REDACTED]",
                    message,
                )
        record.msg = message
        record.args = ()
        return True


def configure_logging() -> None:
    """Configure root logger with NFR-18 PII and payload redaction."""
    handler = logging.StreamHandler()
    handler.addFilter(SafeRedactionFilter())
    formatter = logging.Formatter("%(asctime)s %(levelname)s %(name)s %(message)s")
    handler.setFormatter(formatter)

    root_logger = logging.getLogger()
    root_logger.handlers.clear()
    root_logger.addHandler(handler)
    root_logger.setLevel(logging.INFO)
