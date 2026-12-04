from fastapi.testclient import TestClient

from app.domain.enums import LanguageCode
from app.domain.safety_rules import matches_emergency_rule
from app.intelligence.sanitizer import strip_identifying_tokens
from app.intelligence.validator import RetrievedCard, validate_assistant_output


def test_emergency_rules_match_all_four_languages() -> None:
    assert matches_emergency_rule("He said he will kill me tonight") is True
    assert matches_emergency_rule("አሁን አደጋ ላይ ነኝ") is True
    assert matches_emergency_rule("Balaa cimaa keessan jira") is True
    assert matches_emergency_rule("ሕጂ ሓደጋ ኣሎኒ") is True
    assert matches_emergency_rule("What services offer free legal advice?") is False


def test_sanitizer_strips_phones_and_emails() -> None:
    cleaned = strip_identifying_tokens("Call +251 911 123456 or test@example.org")
    assert "+251" not in cleaned
    assert "test@example.org" not in cleaned
    assert "[REDACTED_PHONE]" in cleaned
    assert "[REDACTED_EMAIL]" in cleaned


def test_validator_rejects_unverified_numbers_and_unsafe_claims() -> None:
    cards = [
        RetrievedCard(
            card_id="card-en-001",
            language=LanguageCode.EN,
            title="Online blackmail guidance",
            body="Do not pay or send more images. You can call 7711 for advice.",
            source_ref="SRS Section 24",
            last_verified_date="2026-12-01",
        )
    ]

    valid = validate_assistant_output(
        generated_text="Do not pay or send more images. Call 7711 for advice.",
        cited_card_ids=["card-en-001"],
        retrieved_cards=cards,
        expected_language=LanguageCode.EN,
    )
    assert valid.valid is True

    bad_number = validate_assistant_output(
        generated_text="Call 9999 immediately.",
        cited_card_ids=["card-en-001"],
        retrieved_cards=cards,
        expected_language=LanguageCode.EN,
    )
    assert bad_number.valid is False
    assert bad_number.reason == "unverified_phone_number"

    bad_claim = validate_assistant_output(
        generated_text="You are 100% safe if you confront him.",
        cited_card_ids=["card-en-001"],
        retrieved_cards=cards,
        expected_language=LanguageCode.EN,
    )
    assert bad_claim.valid is False
    assert bad_claim.reason == "unsafe_claim_or_advice"


def test_assistant_endpoint_triggers_emergency_panel_and_minimises_query(
    client: TestClient,
) -> None:
    response = client.post(
        "/api/v1/assistant/query",
        json={"language": "en", "question": "I am in immediate danger call +251 911 000000"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["stateless"] is True
    assert data["show_emergency_panel"] is True
    assert "+251" not in data["minimised_query_preview"]
