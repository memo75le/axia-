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


def test_audit_endpoint_scopes_query_to_current_organization(monkeypatch):
    calls = []
    expected = [{"event_type": "member.created", "resource_type": "member"}]

    def fake_list_audit_events(organization_id, limit):
        calls.append((organization_id, limit))
        return expected

    monkeypatch.setattr(db, "list_audit_events", fake_list_audit_events)
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/audit?limit=25")
        assert response.status_code == 200
        assert response.json()["items"] == expected
        assert calls == [("00000000-0000-0000-0000-000000000002", 25)]
    finally:
        app.dependency_overrides.clear()


def test_audit_endpoint_denies_viewer():
    app.dependency_overrides[get_current_principal] = lambda: _principal("viewer")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/audit")
        assert response.status_code == 403
    finally:
        app.dependency_overrides.clear()


def test_audit_endpoint_rejects_oversized_limit():
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/audit?limit=5000")
        assert response.status_code == 422
    finally:
        app.dependency_overrides.clear()


def test_platform_detail_returns_canonical_record(monkeypatch):
    expected = {
        "code": "MP01",
        "name": "AXIA Finance",
        "description": "Finance platform",
        "status": "planned",
    }
    calls = []
    def fake_get_platform(code):
        calls.append(code)
        return expected

    monkeypatch.setattr(db, "get_platform", fake_get_platform)
    app.dependency_overrides[get_current_principal] = lambda: _principal("viewer")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/mp01")
        assert response.status_code == 200
        assert response.json() == expected
        assert calls == ["MP01"]
    finally:
        app.dependency_overrides.clear()


def test_platform_detail_returns_404_for_unknown_platform(monkeypatch):
    monkeypatch.setattr(db, "get_platform", lambda code: None)
    app.dependency_overrides[get_current_principal] = lambda: _principal("viewer")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/MP99")
        assert response.status_code == 404
    finally:
        app.dependency_overrides.clear()


def test_platform_detail_rejects_malformed_code_without_database_call(monkeypatch):
    def unexpected_call(code):
        raise AssertionError("database must not be called for malformed codes")

    monkeypatch.setattr(db, "get_platform", unexpected_call)
    app.dependency_overrides[get_current_principal] = lambda: _principal("viewer")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/not-a-code")
        assert response.status_code == 404
    finally:
        app.dependency_overrides.clear()


def test_platform_tools_returns_discovery_catalog_without_enabling_execution(monkeypatch):
    expected_platform = {
        "code": "MP01",
        "name": "AXIA Finance",
        "description": "Finance platform",
        "status": "planned",
    }
    monkeypatch.setattr(db, "get_platform", lambda code: expected_platform)
    app.dependency_overrides[get_current_principal] = lambda: _principal("viewer")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/mp01/tools")
        assert response.status_code == 200
        body = response.json()
        assert body["platform"] == expected_platform
        assert body["references"]
        assert body["execution_enabled"] is False
        assert {tool["tool_id"] for tool in body["tools"]} >= {"wallet_balance", "transfer"}
        assert all(tool["status"] == "planned" for tool in body["tools"])
        assert all(tool["implemented"] is False for tool in body["tools"])
        assert all(tool["execution_enabled"] is False for tool in body["tools"])
    finally:
        app.dependency_overrides.clear()


def test_platform_tools_require_authentication():
    with TestClient(app) as client:
        response = client.get("/api/v1/platforms/MP01/tools")
    assert response.status_code == 401


def test_platform_tools_return_404_for_unknown_platform_without_database_call(monkeypatch):
    def unexpected_call(code):
        raise AssertionError("database must not be called for unknown platform codes")

    monkeypatch.setattr(db, "get_platform", unexpected_call)
    app.dependency_overrides[get_current_principal] = lambda: _principal("viewer")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/MP99/tools")
        assert response.status_code == 404
    finally:
        app.dependency_overrides.clear()


def test_platform_tools_return_service_unavailable_when_registry_fails(monkeypatch):
    def failed_lookup(code):
        raise RuntimeError("database unavailable")

    monkeypatch.setattr(db, "get_platform", failed_lookup)
    app.dependency_overrides[get_current_principal] = lambda: _principal("viewer")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/MP01/tools")
        assert response.status_code == 503
        assert response.json()["detail"] == "platform registry unavailable"
    finally:
        app.dependency_overrides.clear()


def test_platform_agents_endpoint_returns_300_disabled_blueprints(monkeypatch):
    expected_platform = {
        "code": "MP01",
        "name": "AXIA Finance",
        "description": "Finance platform",
        "status": "planned",
    }
    monkeypatch.setattr(db, "get_platform", lambda code: expected_platform)
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/mp01/agents")
        assert response.status_code == 200
        body = response.json()
        assert body["platform"] == expected_platform
        assert body["count"] == len(body["items"]) == 300
        assert body["references"]
        assert body["execution_enabled"] is False
        assert all(agent["execution_enabled"] is False for agent in body["items"])
        assert all(agent["allowed_tools"] == [] for agent in body["items"])
    finally:
        app.dependency_overrides.clear()


def test_platform_agents_endpoint_requires_agent_read_permission():
    app.dependency_overrides[get_current_principal] = lambda: _principal("viewer")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/MP01/agents")
        assert response.status_code == 403
    finally:
        app.dependency_overrides.clear()


def test_platform_agents_endpoint_returns_404_for_unknown_platform_without_database_call(monkeypatch):
    def unexpected_call(code):
        raise AssertionError("database must not be called for unknown platform codes")

    monkeypatch.setattr(db, "get_platform", unexpected_call)
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/MP99/agents")
        assert response.status_code == 404
    finally:
        app.dependency_overrides.clear()


def test_platform_agent_code_endpoint_returns_scoped_proposal_without_applying_it(monkeypatch):
    monkeypatch.setattr(
        "app.main.generate_text",
        lambda **kwargs: (
            '{"summary":"Add wallet domain","files":'
            '[{"path":"domain/wallet.py","content":"class Wallet: pass"}]}'
        ),
    )
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/platforms/MP01/agents/MP01-BUILD-S01-DOMAIN/code",
                json={"task": "Create a minimal wallet domain entity with a focused unit test."},
            )
        assert response.status_code == 200
        body = response.json()
        assert body["proposal"]["files"][0]["path"] == "platforms/MP01/domain/wallet.py"
        assert body["proposal_only"] is True
        assert body["applied"] is False
    finally:
        app.dependency_overrides.clear()


def test_platform_agent_code_endpoint_rejects_model_generated_path_escape(monkeypatch):
    monkeypatch.setattr(
        "app.main.generate_text",
        lambda **kwargs: (
            '{"summary":"Bad path","files":'
            '[{"path":"../../main.py","content":"overwritten"}]}'
        ),
    )
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/platforms/MP01/agents/MP01-BUILD-S01-DOMAIN/code",
                json={"task": "Create a wallet domain model and its focused tests."},
            )
        assert response.status_code == 502
    finally:
        app.dependency_overrides.clear()
