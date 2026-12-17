from fastapi.testclient import TestClient
from app.main import app, db


def test_liveness_endpoint():
    with TestClient(app) as client:
        response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json()["status"] == "alive"


def test_system_endpoint_reports_supervisor_shell():
    with TestClient(app) as client:
        response = client.get("/api/v1/system")
    assert response.status_code == 200
    body = response.json()
    assert body["kernel"] == "started"
    assert body["supervisor"]["note"].startswith("Supervision locale")


def test_readiness_endpoint_checks_database(monkeypatch):
    monkeypatch.setattr(db, "check_database", lambda: True)
    with TestClient(app) as client:
        response = client.get("/health/ready")
    assert response.status_code == 200
    assert response.json()["database"] == "connected"


def test_platform_endpoint_returns_registry(monkeypatch):
    expected = [{"code": "MP01", "name": "AXIA Finance", "description": "Test", "status": "planned"}]
    monkeypatch.setattr(db, "list_platforms", lambda: expected)
    with TestClient(app) as client:
        response = client.get("/api/v1/platforms")
    assert response.status_code == 200
    assert response.json()["items"] == expected
