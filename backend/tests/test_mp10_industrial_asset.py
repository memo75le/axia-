import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_ASSET = {
    "asset_reference": "asset-demo",
    "site_reference": "site-demo",
    "status": "maintenance",
    "last_observed_at": "2027-01-02T10:00:00+00:00",
}


def test_industrial_asset_preview_normalizes_aware_observation_time():
    component, normalized = preview_domain_payload("MP10", VALID_ASSET)

    assert component == "IndustrialAsset"
    assert normalized["last_observed_at"] == "2027-01-02T10:00:00Z"
    assert normalized["status"] == "maintenance"


def test_industrial_asset_preview_allows_missing_observation_time():
    _, normalized = preview_domain_payload(
        "MP10",
        {key: value for key, value in VALID_ASSET.items() if key != "last_observed_at"},
    )

    assert normalized["last_observed_at"] is None


def test_industrial_asset_preview_rejects_naive_time_and_unknown_control_fields():
    with pytest.raises(ValidationError, match="timezone"):
        preview_domain_payload(
            "MP10",
            {**VALID_ASSET, "last_observed_at": "2027-01-02T10:00:00"},
        )
    with pytest.raises(ValidationError):
        preview_domain_payload("MP10", {**VALID_ASSET, "shutdown_command": True})
