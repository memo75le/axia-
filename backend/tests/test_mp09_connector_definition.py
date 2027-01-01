import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_CONNECTOR = {
    "connector_id": "connector-demo",
    "provider": "example-provider",
    "status": "planned",
    "capabilities": ["status-read"],
    "credential_reference": "secret://connect/example/test",
}


def test_connector_preview_accepts_secret_reference_without_resolving_it():
    component, normalized = preview_domain_payload("MP09", VALID_CONNECTOR)

    assert component == "ConnectorDefinition"
    assert normalized["credential_reference"] == "secret://connect/example/test"
    assert normalized["status"] == "planned"


@pytest.mark.parametrize("reference", ["plain-text-secret", "https://example.org/key", "secret://"])
def test_connector_preview_rejects_non_reference_credential_values(reference):
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP09",
            {**VALID_CONNECTOR, "credential_reference": reference},
        )


def test_connector_preview_rejects_secret_value_fields():
    with pytest.raises(ValidationError):
        preview_domain_payload("MP09", {**VALID_CONNECTOR, "api_key": "do-not-store"})
