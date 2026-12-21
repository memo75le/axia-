"""AXIA Lab registry API tests; database access is mocked at the adapter boundary."""
from fastapi.testclient import TestClient

from app import db
from app.core.authentication import Principal, get_current_principal
from app.main import app


def principal(role: str) -> Principal:
    return Principal(
        identity_id="00000000-0000-4000-8000-000000000001",
        subject="test-subject",
        organization_id="00000000-0000-4000-8000-000000000002",
        role=role,
    )


def test_lab_registry_read_requires_component_read(monkeypatch):
    monkeypatch.setattr(db, "list_runtime_components", lambda: [
        {"component_key": "axia-lab", "component_type": "service", "display_name": "AXIA Lab"}
    ])
    app.dependency_overrides[get_current_principal] = lambda: principal("operator")
    try:
        response = TestClient(app).get("/api/v1/lab/components")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json()["items"][0]["component_key"] == "axia-lab"


def test_lab_registry_write_requires_component_manage(monkeypatch):
    app.dependency_overrides[get_current_principal] = lambda: principal("operator")
    try:
        response = TestClient(app).put(
            "/api/v1/lab/components/axia-lab",
            json={
                "component_key": "axia-lab",
                "component_type": "service",
                "display_name": "AXIA Lab",
                "lifecycle_status": "development",
                "metadata": {"area": "research"},
            },
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 403


def test_admin_can_register_lab_component(monkeypatch):
    expected = {
        "component_key": "axia-lab",
        "component_type": "service",
        "display_name": "AXIA Lab",
        "lifecycle_status": "development",
        "metadata": {"area": "research"},
    }
    monkeypatch.setattr(db, "upsert_runtime_component", lambda *args: expected)
    app.dependency_overrides[get_current_principal] = lambda: principal("admin")
    try:
        response = TestClient(app).put(
            "/api/v1/lab/components/axia-lab",
            json=expected,
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json() == expected
