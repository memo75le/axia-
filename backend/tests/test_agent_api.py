"""Protected AXIA agent catalogue and Gemini runtime API tests."""
from fastapi.testclient import TestClient

from app.core.authentication import Principal, get_current_principal
from app.main import app


def principal(role: str) -> Principal:
    return Principal(
        identity_id="00000000-0000-4000-8000-000000000001",
        subject="test-subject",
        organization_id="00000000-0000-4000-8000-000000000002",
        role=role,
    )


def test_agent_catalogue_exposes_54_agents_to_operator():
    app.dependency_overrides[get_current_principal] = lambda: principal("operator")
    try:
        response = TestClient(app).get("/api/v1/agents")
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json()["count"] == 54
    assert response.json()["items"][0]["agent_id"] == "AG-001"
    assert response.json()["items"][-1]["agent_id"] == "AG-054"


def test_agent_run_is_denied_to_operator():
    app.dependency_overrides[get_current_principal] = lambda: principal("operator")
    try:
        response = TestClient(app).post(
            "/api/v1/agents/AG-001/run",
            json={"task": "Prépare un plan de travail."},
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 403


def test_admin_can_run_allowlisted_agent_with_mocked_gemini(monkeypatch):
    from app import main

    monkeypatch.setattr(main, "generate_text", lambda **kwargs: "Réponse de test")
    app.dependency_overrides[get_current_principal] = lambda: principal("admin")
    try:
        response = TestClient(app).post(
            "/api/v1/agents/AG-001/run",
            json={"task": "Prépare un plan de travail."},
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 200
    assert response.json()["agent_id"] == "AG-001"
    assert response.json()["provider"] == "google_gemini"
    assert response.json()["output"] == "Réponse de test"
    assert response.json()["github_actions"] == "not_executed"


def test_unknown_agent_is_rejected_before_provider_call(monkeypatch):
    from app import main

    def fail_if_called(**kwargs):
        raise AssertionError("Gemini must not be called for an unknown agent")

    monkeypatch.setattr(main, "generate_text", fail_if_called)
    app.dependency_overrides[get_current_principal] = lambda: principal("admin")
    try:
        response = TestClient(app).post(
            "/api/v1/agents/AG-999/run",
            json={"task": "Run this task."},
        )
    finally:
        app.dependency_overrides.clear()

    assert response.status_code == 404
