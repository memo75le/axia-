import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_PLAN = {
    "crop_id": "crop-demo",
    "crop_name": "Maize",
    "region_code": "CI-ABJ",
    "season": "main",
    "planting_date": "2027-03-01",
    "area_hectares": 2.5,
}


def test_crop_plan_preview_normalizes_date_and_area():
    component, normalized = preview_domain_payload("MP13", VALID_PLAN)

    assert component == "CropPlan"
    assert normalized["planting_date"] == "2027-03-01"
    assert normalized["area_hectares"] == 2.5


@pytest.mark.parametrize("area", [0, -0.5, 100_001])
def test_crop_plan_preview_rejects_area_outside_schema(area):
    with pytest.raises(ValidationError):
        preview_domain_payload("MP13", {**VALID_PLAN, "area_hectares": area})


def test_crop_plan_preview_rejects_invalid_date_season_and_extra_fields():
    with pytest.raises(ValidationError):
        preview_domain_payload("MP13", {**VALID_PLAN, "planting_date": "not-a-date"})
    with pytest.raises(ValidationError):
        preview_domain_payload("MP13", {**VALID_PLAN, "season": "monsoon"})
    with pytest.raises(ValidationError):
        preview_domain_payload("MP13", {**VALID_PLAN, "yield_forecast": 1000})
