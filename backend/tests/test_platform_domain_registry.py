from fastapi.testclient import TestClient
import pytest
from pydantic import ValidationError
import os

from app.core.authentication import Principal, get_current_principal
from app.main import app
from app.main import platform_sandbox
from app.platforms.implementation_registry import (
    get_platform_implementation,
    list_platform_implementations,
)
from app.platforms.domain_registry import DOMAIN_MODELS, preview_domain_payload


VALID_PAYLOADS = {
    "MP01": {
        "account_id": "wallet-1",
        "owner_id": "owner-1",
        "currency": "XAF",
        "opening_balance_units": 0,
    },
    "MP02": {
        "product_code": "health-basic",
        "name": "Health Basic",
        "category": "health",
        "premium_units": 500,
        "coverage_limit_units": 100_000,
        "billing_period": "monthly",
        "currency": "XAF",
    },
    "MP03": {
        "patient_reference": "patient-1",
        "provider_reference": "provider-1",
        "starts_at": "2027-01-01T10:00:00+00:00",
        "duration_minutes": 30,
        "consent_confirmed": True,
    },
    "MP04": {
        "title": "Climate observations",
        "source_url": "https://example.org/dataset",
        "license_id": "CC-BY-4.0",
        "sha256": "a" * 64,
        "keywords": ["climate"],
    },
    "MP05": {
        "course_id": "course-1",
        "title": "Introduction",
        "language": "fr",
        "duration_minutes": 60,
        "level": "introductory",
    },
    "MP06": {
        "listing_id": "property-1",
        "title": "Two-bedroom home",
        "region_code": "CI-ABJ",
        "property_type": "house",
        "area_square_meters": 80,
        "price_units": 10_000_000,
        "currency": "XOF",
    },
    "MP07": {
        "product_id": "api-1",
        "name": "Catalogue API",
        "version": "1.0.0",
        "base_path": "/api/v1/catalogue",
        "authentication": "required",
        "scopes": ["catalogue:read"],
    },
    "MP08": {
        "model_id": "model-1",
        "version": "1",
        "task": "text",
        "provider": "internal",
        "evaluation_score": 0.9,
        "dataset_provenance": "Documented sample dataset",
    },
    "MP09": {
        "connector_id": "connector-1",
        "provider": "payment-provider",
        "status": "planned",
        "capabilities": ["payment-status"],
        "credential_reference": "secret://payments/test",
    },
    "MP10": {
        "asset_reference": "asset-1",
        "site_reference": "site-1",
        "status": "active",
        "last_observed_at": "2027-01-01T10:00:00+00:00",
    },
    "MP11": {
        "kit_id": "solar-kit-1",
        "rated_power_watts": 150,
        "availability": "planned",
        "region_code": "CI-ABJ",
    },
    "MP12": {
        "policy_id": "policy-1",
        "title": "Civil protection policy",
        "scope": "civil_protection",
        "review_status": "draft",
        "owner_reference": "team-1",
    },
    "MP13": {
        "crop_id": "crop-1",
        "crop_name": "Maize",
        "region_code": "CI-ABJ",
        "season": "main",
        "planting_date": "2027-03-01",
        "area_hectares": 2.5,
    },
    "MP14": {
        "sender_id": "sender-1",
        "recipient_id": "recipient-1",
        "actor_id": "operator-1",
    },
    "MP15": {
        "article_id": "article-1",
        "title": "Community report",
        "author_reference": "author-1",
        "rights_statement": "All rights reserved",
        "language": "fr",
        "publication_status": "draft",
    },
    "MP16": {
        "seller_id": "seller-1",
        "title": "Used bicycle",
        "description": "Good condition",
        "price_units": 15_000,
        "currency": "XOF",
        "duration_days": 7,
    },
    "MP17": {
        "service_code": "service-1",
        "name": "Civil records request",
        "agency": "Public registry",
        "description": "Request civil records online",
        "public_url": "https://example.org/services/civil-records",
    },
    "MP18": {
        "community_id": "community-1",
        "name": "Local gardeners",
        "visibility": "public",
        "moderation_mode": "review_required",
        "owner_reference": "owner-1",
    },
    "MP19": {
        "event_id": "event-1",
        "name": "Community concert",
        "venue_reference": "venue-1",
        "starts_at": "2027-01-01T10:00:00+00:00",
        "ends_at": "2027-01-01T12:00:00+00:00",
        "capacity": 100,
        "accessible": True,
    },
    "MP20": {
        "collection_id": "collection-1",
        "title": "Regional biodiversity survey",
        "license_id": "CC-BY-4.0",
        "bbox": [-5.0, 4.0, -3.0, 6.0],
        "temporal_start": "2027-01-01T00:00:00+00:00",
        "temporal_end": "2027-02-01T00:00:00+00:00",
    },
}


def _viewer():
    return Principal(
        identity_id="00000000-0000-0000-0000-000000000001",
        subject="domain-preview-test",
        organization_id="00000000-0000-0000-0000-000000000002",
        role="viewer",
    )


def _owner():
    return Principal(
        identity_id="00000000-0000-0000-0000-000000000001",
        subject="sandbox-owner-test",
        organization_id="00000000-0000-0000-0000-000000000002",
        role="owner",
    )


@pytest.mark.parametrize("code", [f"MP{i:02}" for i in range(1, 21)])
def test_each_platform_has_a_validatable_domain_contract(code):
    assert code in DOMAIN_MODELS
    component, normalized = preview_domain_payload(code, VALID_PAYLOADS[code])
    assert component == DOMAIN_MODELS[code].__name__
    assert normalized


def test_domain_preview_endpoint_validates_all_twenty_contracts_without_persisting():
    app.dependency_overrides[get_current_principal] = _viewer
    try:
        with TestClient(app) as client:
            for code, payload in VALID_PAYLOADS.items():
                response = client.post(
                    f"/api/v1/platforms/{code}/domain/preview",
                    json=payload,
                )
                assert response.status_code == 200
                assert response.json()["platform_code"] == code
                assert response.json()["persisted"] is False
                assert response.json()["validated"]
    finally:
        app.dependency_overrides.clear()


def test_domain_preview_rejects_unknown_fields():
    payload = {**VALID_PAYLOADS["MP01"], "raw_secret": "must-not-be-accepted"}
    with pytest.raises(ValidationError):
        preview_domain_payload("MP01", payload)


def test_domain_preview_rejects_invalid_input_without_echoing_values():
    app.dependency_overrides[get_current_principal] = _viewer
    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/platforms/MP01/domain/preview",
                json={"account_id": "raw-secret-value"},
            )
        assert response.status_code == 422
        assert "raw-secret-value" not in response.text
    finally:
        app.dependency_overrides.clear()


def test_domain_preview_requires_authentication():
    with TestClient(app) as client:
        response = client.post(
            "/api/v1/platforms/MP01/domain/preview",
            json=VALID_PAYLOADS["MP01"],
        )
    assert response.status_code == 401


def test_domain_preview_returns_not_found_for_unknown_platform():
    app.dependency_overrides[get_current_principal] = _viewer
    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/platforms/MP99/domain/preview",
                json={},
            )
        assert response.status_code == 404
    finally:
        app.dependency_overrides.clear()


def test_temporal_domain_constraints_reject_naive_or_reversed_timestamps():
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP03",
            {
                **VALID_PAYLOADS["MP03"],
                "starts_at": "2027-01-01T10:00:00",
            },
        )
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP19",
            {
                **VALID_PAYLOADS["MP19"],
                "ends_at": "2027-01-01T09:00:00+00:00",
            },
        )


def test_platform_sandbox_crud_covers_all_twenty_platforms(monkeypatch):
    monkeypatch.setenv("AXIA_PLATFORM_SANDBOX", "true")
    app.dependency_overrides[get_current_principal] = lambda: _owner()
    try:
        with TestClient(app) as client:
            for code, payload in VALID_PAYLOADS.items():
                created = client.post(
                    f"/api/v1/platforms/{code}/sandbox/items",
                    json=payload,
                )
                assert created.status_code == 200
                item = created.json()
                item_id = item["item_id"]
                assert item["platform_code"] == code
                assert item["payload"]

                listed = client.get(
                    f"/api/v1/platforms/{code}/sandbox/items"
                )
                assert listed.status_code == 200
                assert listed.json()["persisted"] is False
                assert any(
                    entry["item_id"] == item_id
                    for entry in listed.json()["items"]
                )

                fetched = client.get(
                    f"/api/v1/platforms/{code}/sandbox/items/{item_id}"
                )
                assert fetched.status_code == 200
                assert fetched.json()["item_id"] == item_id

                deleted = client.delete(
                    f"/api/v1/platforms/{code}/sandbox/items/{item_id}"
                )
                assert deleted.status_code == 200
                assert deleted.json()["deleted"] is True
    finally:
        app.dependency_overrides.clear()


def test_platform_sandbox_is_disabled_by_default(monkeypatch):
    monkeypatch.delenv("AXIA_PLATFORM_SANDBOX", raising=False)
    app.dependency_overrides[get_current_principal] = lambda: _owner()
    try:
        with TestClient(app) as client:
            response = client.post(
                "/api/v1/platforms/MP01/sandbox/items",
                json=VALID_PAYLOADS["MP01"],
            )
        assert response.status_code == 404
    finally:
        app.dependency_overrides.clear()


def test_implementation_registry_covers_all_twenty_platforms():
    items = list_platform_implementations()
    assert len(items) == 20
    assert {item["code"] for item in items} == {
        f"MP{number:02}" for number in range(1, 21)
    }
    for item in items:
        assert item["domain_component"]
        assert item["sandbox_operations"]
        assert item["real_world_operations_enabled"] is False
        assert item["implementation_status"] == "sandbox-only"


def test_implementation_endpoint_returns_canonical_sandbox_inventory(monkeypatch):
    monkeypatch.setattr(
        "app.main.db.get_platform",
        lambda code: {"code": code, "name": "Test"},
    )
    app.dependency_overrides[get_current_principal] = lambda: _viewer()
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/MP20/implementation")
            inventory = client.get("/api/v1/platforms/implementations")
        assert response.status_code == 200
        assert response.json()["code"] == "MP20"
        assert response.json()["implementation_status"] == "sandbox-only"
        assert inventory.status_code == 200
        assert inventory.json()["count"] == 20
    finally:
        app.dependency_overrides.clear()


def test_unknown_platform_implementation_returns_none():
    assert get_platform_implementation("MP99") is None


@pytest.mark.parametrize("code", [f"MP{i:02}" for i in range(1, 21)])
def test_navigation_covers_every_platform(code):
    app.dependency_overrides[get_current_principal] = lambda: _viewer()
    try:
        with TestClient(app) as client:
            response = client.get(f"/api/v1/platforms/{code}/navigation")
        assert response.status_code == 200
        body = response.json()
        assert body["platform_code"] == code
        assert body["enabled"] is False
        assert {item["key"] for item in body["items"]} == {
            "overview",
            "catalogue",
            "activity",
            "domain",
            "sandbox",
            "history",
            "settings",
        }
        assert len(body["items"]) <= 7
        assert all(item["icon"] and item["label"] for item in body["items"])
        assert len(body["breadcrumbs"]) <= 3
        assert len(body["settings_levels"]) == 5
        assert all(level["configurable"] is False for level in body["settings_levels"])
    finally:
        app.dependency_overrides.clear()


def test_platform_settings_get_and_update(monkeypatch):
    app.dependency_overrides[get_current_principal] = lambda: Principal(
        identity_id="00000000-0000-0000-0000-000000000001",
        subject="settings-owner",
        organization_id="00000000-0000-0000-0000-000000000002",
        role="owner",
    )
    try:
        with TestClient(app) as client:
            before = client.get("/api/v1/platforms/MP01/settings")
            assert before.status_code == 200
            assert before.json()["enabled"] is False

            updated = client.put(
                "/api/v1/platforms/MP01/settings",
                json={
                    "display_name": "AXIA Finance",
                    "enabled": True,
                    "locale": "fr",
                    "notifications": True,
                    "notes": "Sandbox local",
                },
            )
            assert updated.status_code == 200
            assert updated.json()["enabled"] is True
            assert updated.json()["notifications"] is True

            navigation = client.get("/api/v1/platforms/MP01/navigation")
            assert navigation.status_code == 200
            assert navigation.json()["enabled"] is True
    finally:
        app.dependency_overrides.clear()


def test_viewer_cannot_update_platform_settings():
    app.dependency_overrides[get_current_principal] = lambda: _viewer()
    try:
        with TestClient(app) as client:
            response = client.put(
                "/api/v1/platforms/MP01/settings",
                json={
                    "display_name": "AXIA Finance",
                    "enabled": True,
                    "locale": "fr",
                    "notifications": True,
                    "notes": "",
                },
            )
        assert response.status_code == 403
    finally:
        app.dependency_overrides.clear()


def test_admin_cannot_change_system_wide_platform_settings():
    app.dependency_overrides[get_current_principal] = lambda: Principal(
        identity_id="00000000-0000-0000-0000-000000000001",
        subject="settings-admin",
        organization_id="00000000-0000-0000-0000-000000000002",
        role="admin",
    )
    try:
        with TestClient(app) as client:
            response = client.put(
                "/api/v1/platforms/MP01/settings",
                json={
                    "display_name": "AXIA Finance",
                    "enabled": False,
                    "locale": "fr",
                    "notifications": False,
                    "notes": "",
                },
            )
        assert response.status_code == 403
    finally:
        app.dependency_overrides.clear()


def test_unknown_navigation_and_settings_return_404():
    app.dependency_overrides[get_current_principal] = lambda: _viewer()
    try:
        with TestClient(app) as client:
            assert client.get("/api/v1/platforms/MP99/navigation").status_code == 404
            assert client.get("/api/v1/platforms/MP99/settings").status_code == 404
    finally:
        app.dependency_overrides.clear()


def test_public_platform_navigation_omits_permission_metadata():
    with TestClient(app) as client:
        response = client.get("/api/v1/platforms/MP01/navigation")
    assert response.status_code == 200
    body = response.json()
    assert body["platform_code"] == "MP01"
    assert len(body["items"]) == 7
    assert all({"key", "icon", "label", "status"} <= set(item) for item in body["items"])
    assert all("permission" not in item for item in body["items"])
    assert all("write_permission" not in item for item in body["items"])
    assert all("can_manage" not in item for item in body["items"])


def test_private_platform_navigation_menu_requires_authentication():
    with TestClient(app) as client:
        response = client.get("/api/v1/platforms/MP01/navigation/menu")
    assert response.status_code == 401


def test_platform_navigation_menu_filters_by_role_and_marks_manage_access():
    app.dependency_overrides[get_current_principal] = lambda: _viewer()
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/MP01/navigation/menu")
        assert response.status_code == 200
        items = response.json()["items"]
        assert all(item["permission"] == "platform:read" for item in items)
        settings = next(item for item in items if item["key"] == "settings")
        assert settings["can_manage"] is False
    finally:
        app.dependency_overrides.clear()


def test_platform_navigation_menu_marks_owner_manage_access():
    app.dependency_overrides[get_current_principal] = lambda: _owner()
    try:
        with TestClient(app) as client:
            response = client.get("/api/v1/platforms/MP01/navigation/menu")
        assert response.status_code == 200
        settings = next(
            item for item in response.json()["items"] if item["key"] == "settings"
        )
        assert settings["can_manage"] is True
        assert settings["write_permission"] == "system:operate"
    finally:
        app.dependency_overrides.clear()


@pytest.mark.parametrize("code", [f"MP{i:02}" for i in range(1, 21)])
def test_settings_are_available_for_every_platform(code):
    app.dependency_overrides[get_current_principal] = lambda: _viewer()
    try:
        with TestClient(app) as client:
            response = client.get(f"/api/v1/platforms/{code}/settings")
        assert response.status_code == 200
        assert response.json()["platform_code"] == code
    finally:
        app.dependency_overrides.clear()


def test_global_navigation_api_requires_authenticated_platform_reader():
    with TestClient(app) as client:
        response = client.get("/api/v1/navigation")
    assert response.status_code == 401
