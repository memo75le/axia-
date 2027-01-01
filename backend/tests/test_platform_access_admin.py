from fastapi.testclient import TestClient

from app.main import app, db
from app.core.authentication import Principal, get_current_principal


def _principal(identity_id="00000000-0000-0000-0000-000000000001", role="owner"):
    return Principal(
        identity_id=identity_id,
        subject="test-subject",
        organization_id="00000000-0000-0000-0000-000000000002",
        role=role,
    )


def test_customer_owner_cannot_review_global_platform_access(monkeypatch):
    monkeypatch.setattr(db, "is_platform_admin", lambda identity_id: False)
    app.dependency_overrides[get_current_principal] = lambda: _principal()
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/identity/platform-access/admin/requests")
        assert response.status_code == 403
    finally:
        app.dependency_overrides.clear()


def test_platform_admin_can_list_pending_requests(monkeypatch):
    calls = []
    monkeypatch.setattr(db, "is_platform_admin", lambda identity_id: identity_id == "platform-admin")
    monkeypatch.setattr(db, "list_platform_access_requests",
                        lambda status, limit: calls.append((status, limit)) or [{"request_id": "req-1"}])
    app.dependency_overrides[get_current_principal] = lambda: _principal("platform-admin")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/identity/platform-access/admin/requests?limit=25")
        assert response.status_code == 200
        assert response.json()["items"] == [{"request_id": "req-1"}]
        assert calls == [("pending", 25)]
    finally:
        app.dependency_overrides.clear()


def test_platform_admin_can_approve_access_request(monkeypatch):
    calls = []
    monkeypatch.setattr(db, "is_platform_admin", lambda identity_id: True)
    monkeypatch.setattr(db, "review_platform_access_request",
                        lambda **kwargs: calls.append(kwargs) or {
                            "request_id": "req-1", "status": "approved",
                            "entitlement_status": "active",
                        })
    app.dependency_overrides[get_current_principal] = lambda: _principal("platform-admin")
    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/identity/platform-access/admin/requests/req-1/decision",
                json={"decision": "approved", "note": "Validated by AXIA operations"},
            )
        assert response.status_code == 200
        assert response.json()["entitlement_status"] == "active"
        assert calls[0]["reviewer_identity_id"] == "platform-admin"
        assert calls[0]["decision"] == "approved"
    finally:
        app.dependency_overrides.clear()


def test_platform_admin_cannot_decide_invalid_decision(monkeypatch):
    monkeypatch.setattr(db, "is_platform_admin", lambda identity_id: True)
    app.dependency_overrides[get_current_principal] = lambda: _principal("platform-admin")
    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/identity/platform-access/admin/requests/req-1/decision",
                json={"decision": "active"},
            )
        assert response.status_code == 422
    finally:
        app.dependency_overrides.clear()


def test_access_request_review_conflict_returns_409(monkeypatch):
    monkeypatch.setattr(db, "is_platform_admin", lambda identity_id: True)
    monkeypatch.setattr(db, "review_platform_access_request", lambda **kwargs: None)
    app.dependency_overrides[get_current_principal] = lambda: _principal("platform-admin")
    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/identity/platform-access/admin/requests/req-1/decision",
                json={"decision": "rejected", "note": "Insufficient details"},
            )
        assert response.status_code == 409
    finally:
        app.dependency_overrides.clear()
