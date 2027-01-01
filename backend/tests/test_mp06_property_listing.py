import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_LISTING = {
    "listing_id": "listing-demo",
    "title": "Synthetic apartment listing",
    "region_code": "CI-ABJ",
    "property_type": "apartment",
    "area_square_meters": 65,
    "price_units": 0,
    "currency": "XOF",
}


def test_property_listing_preview_accepts_zero_price_and_normalizes():
    component, normalized = preview_domain_payload("MP06", VALID_LISTING)

    assert component == "PropertyListing"
    assert normalized["price_units"] == 0
    assert normalized["currency"] == "XOF"


@pytest.mark.parametrize(
    "changes",
    [
        {"area_square_meters": 0},
        {"price_units": -1},
        {"currency": "xof"},
        {"property_type": "vehicle"},
    ],
)
def test_property_listing_preview_rejects_values_outside_schema(changes):
    with pytest.raises(ValidationError):
        preview_domain_payload("MP06", {**VALID_LISTING, **changes})


def test_property_listing_preview_rejects_unverified_ownership_claim_field():
    with pytest.raises(ValidationError):
        preview_domain_payload("MP06", {**VALID_LISTING, "ownership_verified": True})
