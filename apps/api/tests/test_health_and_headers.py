from fastapi.testclient import TestClient


def test_health_endpoint_and_security_headers(client: TestClient) -> None:
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["synthetic_mode"] is True

    # NFR-06 & NFR-17 security and no-store headers
    assert response.headers["x-content-type-options"] == "nosniff"
    assert response.headers["x-frame-options"] == "DENY"
    assert response.headers["referrer-policy"] == "no-referrer"
    assert response.headers["cache-control"] == "no-store"


def test_unimplemented_contract_returns_501_without_fabricating_data(client: TestClient) -> None:
    response = client.get("/api/v1/services")
    assert response.status_code == 501
    assert response.json()["detail"]["status"] == "FUT"
