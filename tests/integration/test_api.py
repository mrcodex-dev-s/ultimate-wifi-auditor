
"""Integration tests for the FastAPI backend."""

from fastapi.testclient import TestClient

from apps.api.main import app

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200

    data = response.json()

    assert data["status"] == "healthy"
    assert data["version"] == "0.1.0"


def test_info_endpoint():
    response = client.get("/api/v1/info")

    assert response.status_code == 200

    data = response.json()

    assert data["name"] == "ULTIMATE WiFi Auditor"
    assert data["status"] == "under_development"


def test_status_endpoint():
    response = client.get("/api/v1/status")

    assert response.status_code == 200

    data = response.json()

    assert data["api"] == "online"
