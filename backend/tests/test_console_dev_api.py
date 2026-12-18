"""Read-only Console-Dev overview API tests."""
from fastapi.testclient import TestClient

from app import db
from app.core.authentication import Principal, get_current_principal
from app.main import app


def principal(role: str = "owner") -> Principal:
    return Principal(
        identity_id="00000000-0000-4000-8000-000000000001",
        subject="console-dev-test",
        organization_id="00000000-0000-4000-8000-000000000002",
        role=role,
    )


def test_console_dev_overview_returns_scoped_read_only_snapshot(monkeypatch):
    platforms = [
        {"code": "MP01", "name": "AXIA Finance", "description": "", "status": "development"},
        {"code": "MP02", "name": "AXIA Assurance", "description": "", "status": "planned"},
    ]
    components = [
        {"component_key": "axia-lab", "component_type": "service", "display_name": "AXIA Lab"},
        {"component_key": "api-gateway", "component_type": "service", "display_name": "API Gateway"},
        {"component_key": "agent-001", "component_type": "agent", "display_name": "SANDRA"},
    ]
    audit = [{
        "event_type": "component.updated",
        "resource_type": "component",
        "resource_id": "axia-lab",
        "occurred_at": "2026-12-18T00:00:00Z",
        "metadata": {"must_not_be_returned": "private"},
    }]
    calls = []
    monkeypatch.setattr(db, "list_platforms", lambda: platforms)
    monkeypatch.setattr(db, "list_runtime_components", lambda: components)

    def list_audit_events(organization_id, limit):
        calls.append((organization_id, limit))
        return audit

    monkeypatch.setattr(db, "list_audit_events", list_audit_events)
    app.dependency_overrides[get_current_principal] = lambda: principal("owner")
    try:
        response = TestClient(app).get("/api/v1/admin/console/overview")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    body = response.json()
    assert body["scope"] == "organization"
    assert body["platforms"]["count"] == 2
    assert body["platforms"]["status_counts"] == {"development": 1, "planned": 1}
    assert body["components"]["type_counts"] == {"service": 2, "agent": 1}
    assert body["agents"]["count"] == 54
    assert body["architecture"]["production_deployment"] is False
    assert body["capabilities"] == {
        "read_only": True,
        "deployment": False,
        "infrastructure_mutation": False,
        "financial_operations": False,
    }
    assert "metadata" not in body["recent_activity"][0]
    assert calls == [("00000000-0000-4000-8000-000000000002", 10)]


def test_console_dev_overview_denies_non_system_operator():
    app.dependency_overrides[get_current_principal] = lambda: principal("viewer")
    try:
        response = TestClient(app).get("/api/v1/admin/console/overview")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 403


def test_console_dev_overview_returns_service_unavailable_when_registry_fails(monkeypatch):
    monkeypatch.setattr(db, "list_platforms", lambda: (_ for _ in ()).throw(RuntimeError("db offline")))
    app.dependency_overrides[get_current_principal] = lambda: principal("owner")
    try:
        response = TestClient(app).get("/api/v1/admin/console/overview")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 503
    assert response.json()["detail"] == "Console-Dev overview data unavailable"


def test_console_dev_overview_requires_authentication():
    response = TestClient(app).get("/api/v1/admin/console/overview")
    assert response.status_code == 401
