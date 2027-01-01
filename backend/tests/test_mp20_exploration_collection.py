import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_COLLECTION = {
    "collection_id": "collection-demo",
    "title": "Synthetic biodiversity survey",
    "license_id": "CC-BY-4.0",
    "bbox": [-5.0, 4.0, -3.0, 6.0],
    "temporal_start": "2027-01-01T00:00:00+00:00",
    "temporal_end": "2027-02-01T00:00:00+00:00",
}


def test_exploration_collection_preview_normalizes_bounds():
    component, normalized = preview_domain_payload("MP20", VALID_COLLECTION)

    assert component == "ExplorationCollection"
    assert normalized["bbox"] == [-5.0, 4.0, -3.0, 6.0]
    assert normalized["temporal_start"] == "2027-01-01T00:00:00Z"


@pytest.mark.parametrize(
    "bbox",
    [
        [-181, 4, -3, 6],
        [-5, -91, -3, 6],
        [-3, 4, -5, 6],
        [-5, 6, -3, 4],
        [-5, 4, -3],
    ],
)
def test_exploration_collection_preview_rejects_invalid_bbox(bbox):
    with pytest.raises(ValidationError):
        preview_domain_payload("MP20", {**VALID_COLLECTION, "bbox": bbox})


def test_exploration_collection_preview_rejects_naive_or_reversed_time_bounds():
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP20",
            {**VALID_COLLECTION, "temporal_start": "2027-01-01T00:00:00"},
        )
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP20",
            {**VALID_COLLECTION, "temporal_end": "2026-12-31T23:59:00+00:00"},
        )
