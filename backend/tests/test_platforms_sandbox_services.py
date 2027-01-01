"""Tests unitaires du service sandbox générique des 20 plateformes AXIA."""
import pytest

from app.platforms.domain_registry import DOMAIN_MODELS
from app.platforms.sandbox_services import (
    DuplicateServiceItem,
    InvalidServicePayload,
    PlatformSandboxService,
    UnknownServiceItem,
    build_all_services,
    service_status,
)

VALID_PAYLOADS = {
    "MP01": {"account_id": "wallet-1", "owner_id": "owner-1", "currency": "XAF", "opening_balance_units": 0},
    "MP02": {"product_code": "health-basic", "name": "Health Basic", "category": "health", "premium_units": 500, "coverage_limit_units": 100_000, "billing_period": "monthly", "currency": "XAF"},
    "MP03": {"patient_reference": "patient-1", "provider_reference": "provider-1", "starts_at": "2027-01-01T10:00:00+00:00", "duration_minutes": 30, "consent_confirmed": True},
    "MP04": {"title": "Climate observations", "source_url": "https://example.org/dataset", "license_id": "CC-BY-4.0", "sha256": "a" * 64, "keywords": ["climate"]},
    "MP05": {"course_id": "course-1", "title": "Introduction", "language": "fr", "duration_minutes": 60, "level": "introductory"},
    "MP06": {"listing_id": "property-1", "title": "Two-bedroom home", "region_code": "CI-ABJ", "property_type": "house", "area_square_meters": 80, "price_units": 10_000_000, "currency": "XOF"},
    "MP07": {"product_id": "api-1", "name": "Catalogue API", "version": "1.0.0", "base_path": "/api/v1/catalogue", "authentication": "required", "scopes": ["catalogue:read"]},
    "MP08": {"model_id": "model-1", "version": "1", "task": "text", "provider": "internal", "evaluation_score": 0.9, "dataset_provenance": "Documented sample dataset"},
    "MP09": {"connector_id": "connector-1", "provider": "payment-provider", "status": "planned", "capabilities": ["payment-status"], "credential_reference": "secret://payments/test"},
    "MP10": {"asset_reference": "asset-1", "site_reference": "site-1", "status": "active", "last_observed_at": "2027-01-01T10:00:00+00:00"},
    "MP11": {"kit_id": "solar-kit-1", "rated_power_watts": 150, "availability": "planned", "region_code": "CI-ABJ"},
    "MP12": {"policy_id": "policy-1", "title": "Civil protection policy", "scope": "civil_protection", "review_status": "draft", "owner_reference": "team-1"},
    "MP13": {"crop_id": "crop-1", "crop_name": "Maize", "region_code": "CI-ABJ", "season": "main", "planting_date": "2027-03-01", "area_hectares": 2.5},
    "MP14": {"sender_id": "sender-1", "recipient_id": "recipient-1", "actor_id": "operator-1"},
    "MP15": {"article_id": "article-1", "title": "Community report", "author_reference": "author-1", "rights_statement": "All rights reserved", "language": "fr", "publication_status": "draft"},
    "MP16": {"seller_id": "seller-1", "title": "Used bicycle", "description": "Good condition", "price_units": 15_000, "currency": "XOF", "duration_days": 7},
    "MP17": {"service_code": "service-1", "name": "Civil records request", "agency": "Public registry", "description": "Request civil records online", "public_url": "https://example.org/services/civil-records"},
    "MP18": {"community_id": "community-1", "name": "Local gardeners", "visibility": "public", "moderation_mode": "review_required", "owner_reference": "owner-1"},
    "MP19": {"event_id": "event-1", "name": "Community concert", "venue_reference": "venue-1", "starts_at": "2027-01-01T10:00:00+00:00", "ends_at": "2027-01-01T12:00:00+00:00", "capacity": 100, "accessible": True},
    "MP20": {"collection_id": "collection-1", "title": "Regional biodiversity survey", "license_id": "CC-BY-4.0", "bbox": [-5.0, 4.0, -3.0, 6.0], "temporal_start": "2027-01-01T00:00:00+00:00", "temporal_end": "2027-02-01T00:00:00+00:00"},
}


@pytest.mark.parametrize("code", [f"MP{i:02}" for i in range(1, 21)])
def test_each_platform_has_a_sandbox_service_that_round_trips(code):
    service = PlatformSandboxService(code)
    assert service.real_world_operations_enabled is False
    item = service.create(VALID_PAYLOADS[code], item_id=f"{code}-item")
    assert item.platform_code == code
    assert item.component == DOMAIN_MODELS[code].__name__
    assert service.get(f"{code}-item") == item
    assert service.count() == 1
    assert [i.item_id for i in service.list()] == [f"{code}-item"]
    service.delete(f"{code}-item")
    assert service.count() == 0


@pytest.mark.parametrize("code", [f"MP{i:02}" for i in range(1, 21)])
def test_each_platform_rejects_unknown_fields(code):
    service = PlatformSandboxService(code)
    with pytest.raises(InvalidServicePayload):
        service.create({**VALID_PAYLOADS[code], "raw_secret": "refused"})


def test_duplicate_and_unknown_items_fail_explicitly():
    service = PlatformSandboxService("MP09")
    service.create(VALID_PAYLOADS["MP09"], item_id="dup")
    with pytest.raises(DuplicateServiceItem):
        service.create(VALID_PAYLOADS["MP09"], item_id="dup")
    with pytest.raises(UnknownServiceItem):
        service.get("missing")
    with pytest.raises(UnknownServiceItem):
        service.delete("missing")


def test_unknown_platform_is_refused():
    from app.platforms.sandbox_services import SandboxServiceError

    with pytest.raises(SandboxServiceError):
        PlatformSandboxService("MP99")


def test_build_all_services_covers_twenty_platforms_without_real_operations():
    services = build_all_services()
    assert sorted(services) == [f"MP{i:02}" for i in range(1, 21)]
    status = service_status()
    assert len(status) == 20
    assert all(entry["real_world_operations_enabled"] is False for entry in status.values())
    assert all(entry["status"] == "sandbox" for entry in status.values())
