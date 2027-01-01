import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_KIT = {
    "kit_id": "solar-kit-demo",
    "rated_power_watts": 150,
    "availability": "planned",
    "region_code": "CI-ABJ",
    "notes": "Synthetic catalog record",
}


@pytest.mark.parametrize("power", [150, 500])
def test_solar_kit_preview_accepts_documented_ratings(power):
    component, normalized = preview_domain_payload(
        "MP11",
        {**VALID_KIT, "rated_power_watts": power},
    )

    assert component == "SolarKit"
    assert normalized["rated_power_watts"] == power


def test_solar_kit_preview_rejects_unsupported_ratings_and_availability():
    with pytest.raises(ValidationError):
        preview_domain_payload("MP11", {**VALID_KIT, "rated_power_watts": 1000})
    with pytest.raises(ValidationError):
        preview_domain_payload("MP11", {**VALID_KIT, "availability": "installed"})


def test_solar_kit_preview_rejects_physical_control_fields():
    with pytest.raises(ValidationError):
        preview_domain_payload("MP11", {**VALID_KIT, "remote_shutdown": True})
