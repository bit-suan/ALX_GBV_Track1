from datetime import date

from fastapi.testclient import TestClient

from app.domain.emergency_data import get_active_emergency_contacts


def test_emergency_endpoint_works_without_db_or_ai(client: TestClient) -> None:
    response = client.get("/api/v1/emergency")
    assert response.status_code == 200
    body = response.json()

    assert body["independent_of_ai_and_db"] is True
    assert "does not monitor" in body["honest_notice"].lower()
    assert body["fallback_instruction"]
    # FR-31: Unverified numbers (police 991, ambulance 907) must be hidden until verified
    numbers = [item["number"] for item in body["contacts"]]
    assert "991" not in numbers
    assert "907" not in numbers
    assert body["hidden_unverified_or_expired_count"] >= 2


def test_expired_verified_numbers_are_automatically_hidden() -> None:
    # A date > 90 days after 2026-12-01 should hide 7711 as expired per FR-31
    result = get_active_emergency_contacts(
        max_age_days=90,
        reference_date=date(2027, 4, 15),
    )
    assert result["contacts"] == []
    assert result["hidden_unverified_or_expired_count"] == 3
