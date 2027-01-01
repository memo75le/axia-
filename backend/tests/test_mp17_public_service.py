import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_SERVICE = {
    "service_code": "civil-records-demo",
    "name": "Civil records information",
    "agency": "Synthetic public agency",
    "description": "Information about a fictional service; no applications are submitted.",
    "public_url": "https://example.org/services/civil-records",
    "accessibility_contact": None,
}


def test_public_service_preview_normalizes_metadata_without_contact():
    component, normalized = preview_domain_payload("MP17", VALID_SERVICE)

    assert component == "PublicService"
    assert normalized["public_url"] == "https://example.org/services/civil-records"
    assert normalized["accessibility_contact"] is None


def test_public_service_preview_rejects_non_url_and_unknown_submission_fields():
    with pytest.raises(ValidationError):
        preview_domain_payload("MP17", {**VALID_SERVICE, "public_url": "not-a-url"})
    with pytest.raises(ValidationError):
        preview_domain_payload("MP17", {**VALID_SERVICE, "submit_application": True})
