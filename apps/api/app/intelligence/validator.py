import re
from dataclasses import dataclass

from app.domain.enums import LanguageCode

_PHONE_RE = re.compile(r"(?<!\d)(\+?\d[\d\s\-]{2,}\d|\b\d{3,4}\b)(?![\d%])")
_URL_RE = re.compile(r"https?://\S+", re.IGNORECASE)
_ARTICLE_RE = re.compile(r"\barticle\s+\d+\b", re.IGNORECASE)
_UNSAFE_ADVICE_RE = re.compile(
    r"\b(you are 100% safe|guarantee(?:d)? rescue|confront (?:him|her|the abuser)|"
    r"risk score|high risk score|you must report to police)\b",
    re.IGNORECASE,
)


@dataclass(frozen=True)
class RetrievedCard:
    card_id: str
    language: LanguageCode
    title: str
    body: str
    source_ref: str
    last_verified_date: str


@dataclass(frozen=True)
class ValidationResult:
    valid: bool
    reason: str | None = None


def validate_assistant_output(
    *,
    generated_text: str,
    cited_card_ids: list[str],
    retrieved_cards: list[RetrievedCard],
    expected_language: LanguageCode,
) -> ValidationResult:
    """Validate assistant output against SRS FR-50 and Section 23.5/23.10 rules."""
    if not retrieved_cards:
        return ValidationResult(valid=False, reason="no_retrieved_cards")

    retrieved_map = {card.card_id: card for card in retrieved_cards}
    if not cited_card_ids or any(cid not in retrieved_map for cid in cited_card_ids):
        return ValidationResult(valid=False, reason="uncited_or_unretrieved_card")

    if any(card.language != expected_language for card in retrieved_cards):
        return ValidationResult(valid=False, reason="language_mismatch")

    if _UNSAFE_ADVICE_RE.search(generated_text):
        return ValidationResult(valid=False, reason="unsafe_claim_or_advice")

    corpus = "\n".join(f"{c.title}\n{c.body}\n{c.source_ref}" for c in retrieved_cards)

    for match in _PHONE_RE.finditer(generated_text):
        token = match.group(0).strip()
        if token not in corpus:
            return ValidationResult(valid=False, reason="unverified_phone_number")

    for match in _URL_RE.finditer(generated_text):
        url = match.group(0).rstrip(".,);")
        if url not in corpus:
            return ValidationResult(valid=False, reason="unverified_url")

    for match in _ARTICLE_RE.finditer(generated_text):
        if match.group(0).lower() not in corpus.lower():
            return ValidationResult(valid=False, reason="unverified_legal_article")

    return ValidationResult(valid=True)
