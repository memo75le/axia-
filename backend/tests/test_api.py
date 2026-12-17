from fastapi.testclient import TestClient
from app.main import app, db
from app.core.authentication import Principal, get_current_principal


def _principal(role="owner"):
    return Principal(
        identity_id="00000000-0000-0000-0000-000000000001",
        subject="ci-test-user",
        organization_id="00000000-0000-0000-0000-000000000002",
        role=role,
    )


def test_liveness_endpoint():
    with TestClient(app) as client:
        response = client.get("/health/live")
    assert response.status_code == 200
    assert response.json()["status"] == "alive"


def test_system_endpoint_reports_supervisor_shell():
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/system")
        assert response.status_code == 200
        body = response.json()
        assert body["kernel"] == "started"
        assert body["supervisor"]["note"].startswith("Supervision locale")
    finally:
        app.dependency_overrides.clear()


def test_readiness_endpoint_checks_database(monkeypatch):
    monkeypatch.setattr(db, "check_database", lambda: True)
    with TestClient(app) as client:
        response = client.get("/health/ready")
    assert response.status_code == 200
    assert response.json()["database"] == "connected"


def test_platform_endpoint_returns_registry(monkeypatch):
    expected = [{"code": "MP01", "name": "AXIA Finance", "description": "Test", "status": "planned"}]
    monkeypatch.setattr(db, "list_platforms", lambda: expected)
    app.dependency_overrides[get_current_principal] = lambda: _principal("viewer")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms")
        assert response.status_code == 200
        assert response.json()["items"] == expected
    finally:
        app.dependency_overrides.clear()


def test_platform_endpoint_requires_authentication():
    with TestClient(app) as client:
        response = client.get("/api/v1/platforms")
    assert response.status_code == 401


def test_system_endpoint_denies_viewer():
    app.dependency_overrides[get_current_principal] = lambda: _principal("viewer")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/system")
        assert response.status_code == 403
    finally:
        app.dependency_overrides.clear()


def test_me_endpoint_requires_authentication():
    with TestClient(app) as client:
        response = client.get("/api/v1/me")
    assert response.status_code == 401
