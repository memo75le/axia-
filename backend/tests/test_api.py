from fastapi.testclient import TestClient

from app.main import app, db
from app.core.authentication import Principal, get_current_principal
from app.platforms.mp01.wallet import WalletLedger
from app.platforms.mp16.marketplace import Marketplace
from app.platforms.mp14.delivery import DeliveryTracker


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


def test_global_navigation_is_filtered_for_viewer_role():
    app.dependency_overrides[get_current_principal] = lambda: _principal("viewer")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/navigation")
        assert response.status_code == 200
        keys = {item["key"] for item in response.json()["items"]}
        assert keys == {"dashboard", "products", "workspaces"}
    finally:
        app.dependency_overrides.clear()


def test_public_catalogue_endpoint_returns_only_platform_display_fields(monkeypatch):
    platforms = [
        {
            "code": "MP01",
            "name": "AXIA Finance",
            "description": "Wallet and financial services",
            "status": "planned",
            "internal_id": "not-public",
        }
    ]
    monkeypatch.setattr(db, "list_platforms", lambda: platforms)

    with TestClient(app) as client:
        response = client.get("/api/v1/catalogue/platforms")

    assert response.status_code == 200
    assert response.json() == {
        "items": [
            {
                "code": "MP01",
                "name": "AXIA Finance",
                "description": "Wallet and financial services",
                "status": "planned",
            }
        ]
    }


def test_public_account_page_serves_html():
    with TestClient(app) as client:
        response = client.get("/account/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "Créer un compte AXIA" in response.text


def test_public_console_page_serves_html_with_identity_gate():
    with TestClient(app) as client:
        response = client.get("/console/")
    assert response.status_code == 200
    assert "auth-gate" in response.text
    assert "/api/v1/identity/me" in response.text


def test_identity_config_is_fail_closed_when_provider_is_not_configured(monkeypatch):
    from types import SimpleNamespace
    import app.identity as identity
    monkeypatch.setattr(identity, "settings", SimpleNamespace(
        oidc_issuer="", oidc_client_id="", oidc_redirect_uri="", session_secret="",
        allow_registration=False, require_verified_email=True,
    ))
    with TestClient(app) as client:
        response = client.get("/api/v1/identity/config")
    assert response.status_code == 200
    assert response.json()["login_available"] is False
    assert response.json()["registration_available"] is False


def test_public_catalogue_page_serves_html():
    with TestClient(app) as client:
        response = client.get("/catalogue/")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "AXIA Catalogue" in response.text


def test_platform_navigation_page_and_script_are_served():
    with TestClient(app) as client:
        page = client.get("/catalogue/platform.html")
        script = client.get("/catalogue/platform.js")
    assert page.status_code == 200
    assert 'id="global-sidebar"' in page.text
    assert 'id="command-dialog"' in page.text
    assert script.status_code == 200
    assert "openCommandPalette" in script.text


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


def test_mp01_wallet_sandbox_api_creates_accounts_and_processes_idempotent_transfer(monkeypatch):
    monkeypatch.setenv("AXIA_MP01_WALLET_SANDBOX", "true")
    monkeypatch.setattr("app.main.mp01_wallet_sandbox", WalletLedger())
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            source = client.post(
                "/api/v1/platforms/MP01/wallet/sandbox/accounts",
                json={
                    "account_id": "test-wallet-a",
                    "owner_id": "test-owner-a",
                    "currency": "XAF",
                    "opening_balance_units": 10_000,
                },
            )
            destination = client.post(
                "/api/v1/platforms/MP01/wallet/sandbox/accounts",
                json={
                    "account_id": "test-wallet-b",
                    "owner_id": "test-owner-b",
                    "currency": "XAF",
                },
            )
            payload = {
                "source_account_id": "test-wallet-a",
                "destination_account_id": "test-wallet-b",
                "amount_units": 1_500,
                "idempotency_key": "test-transfer-001",
            }
            first = client.post(
                "/api/v1/platforms/MP01/wallet/sandbox/transfers", json=payload
            )
            retry = client.post(
                "/api/v1/platforms/MP01/wallet/sandbox/transfers", json=payload
            )

        assert source.status_code == destination.status_code == 200
        assert first.status_code == retry.status_code == 200
        assert first.json()["transfer"] == retry.json()["transfer"]
        assert first.json()["source"]["balance_units"] == 8_500
        assert first.json()["destination"]["balance_units"] == 1_500
        assert first.json()["mode"] == "sandbox"
    finally:
        app.dependency_overrides.clear()


def test_mp01_wallet_sandbox_api_is_disabled_by_default(monkeypatch):
    monkeypatch.delenv("AXIA_MP01_WALLET_SANDBOX", raising=False)
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/platforms/MP01/wallet/sandbox/accounts",
                json={
                    "account_id": "disabled-wallet",
                    "owner_id": "test-owner",
                    "currency": "XAF",
                },
            )
        assert response.status_code == 404
        assert response.json()["detail"] == "wallet sandbox is disabled"
    finally:
        app.dependency_overrides.clear()


def test_mp16_market_sandbox_api_creates_listing_and_negotiates_without_payment(monkeypatch):
    monkeypatch.setenv("AXIA_MP16_MARKET_SANDBOX", "true")
    monkeypatch.setattr("app.main.mp16_market_sandbox", Marketplace())
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            listing = client.post(
                "/api/v1/platforms/MP16/market/sandbox/listings",
                json={
                    "seller_id": "seller-1",
                    "title": "Bicyclette",
                    "description": "Vélo en bon état",
                    "price_units": 80_000,
                    "currency": "XAF",
                    "duration_days": 7,
                },
            )
            assert listing.status_code == 200
            listing_body = listing.json()
            offer = client.post(
                f"/api/v1/platforms/MP16/market/sandbox/listings/{listing_body['listing_id']}/offers",
                json={"buyer_id": "buyer-1", "amount_units": 70_000},
            )
            assert offer.status_code == 200
            decision = client.post(
                f"/api/v1/platforms/MP16/market/sandbox/listings/{listing_body['listing_id']}"
                f"/offers/{offer.json()['offer_id']}/decision",
                json={"seller_id": "seller-1", "accept": True},
            )

        assert decision.status_code == 200
        assert decision.json()["status"] == "accepted"
        assert listing_body["duration_days"] == 7
        assert listing_body["status"] == "active"
    finally:
        app.dependency_overrides.clear()


def test_mp16_market_sandbox_api_is_disabled_by_default(monkeypatch):
    monkeypatch.delenv("AXIA_MP16_MARKET_SANDBOX", raising=False)
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/MP16/market/sandbox/listings")
        assert response.status_code == 404
        assert response.json()["detail"] == "market sandbox is disabled"
    finally:
        app.dependency_overrides.clear()


def test_mp14_mobility_sandbox_api_tracks_delivery_status(monkeypatch):
    monkeypatch.setenv("AXIA_MP14_MOBILITY_SANDBOX", "true")
    monkeypatch.setattr("app.main.mp14_delivery_sandbox", DeliveryTracker())
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            created = client.post(
                "/api/v1/platforms/MP14/mobility/sandbox/deliveries",
                json={
                    "sender_id": "sender-1",
                    "recipient_id": "recipient-1",
                    "actor_id": "sender-1",
                },
            )
            delivery_id = created.json()["delivery_id"]
            accepted = client.post(
                f"/api/v1/platforms/MP14/mobility/sandbox/deliveries/{delivery_id}/status",
                json={"status": "accepted", "actor_id": "courier-1"},
            )
            skipped_state = client.post(
                f"/api/v1/platforms/MP14/mobility/sandbox/deliveries/{delivery_id}/status",
                json={"status": "delivered", "actor_id": "recipient-1"},
            )

        assert created.status_code == accepted.status_code == 200
        assert accepted.json()["status"] == "accepted"
        assert skipped_state.status_code == 409
    finally:
        app.dependency_overrides.clear()


def test_mp14_mobility_sandbox_api_is_disabled_by_default(monkeypatch):
    monkeypatch.delenv("AXIA_MP14_MOBILITY_SANDBOX", raising=False)
    app.dependency_overrides[get_current_principal] = lambda: _principal("owner")
    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/platforms/MP14/mobility/sandbox/deliveries",
                json={
                    "sender_id": "sender-1",
                    "recipient_id": "recipient-1",
                    "actor_id": "sender-1",
                },
            )
        assert response.status_code == 404
        assert response.json()["detail"] == "mobility sandbox is disabled"
    finally:
        app.dependency_overrides.clear()
