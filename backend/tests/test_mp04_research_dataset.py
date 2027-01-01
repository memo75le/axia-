import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_DATASET = {
    "title": "Synthetic climate observations",
    "source_url": "https://example.org/dataset",
    "license_id": "CC-BY-4.0",
    "sha256": "a" * 64,
    "keywords": ["climate", "synthetic"],
}


def test_research_dataset_preview_normalizes_metadata_without_ingestion():
    component, normalized = preview_domain_payload("MP04", VALID_DATASET)

    assert component == "ResearchDataset"
    assert normalized["source_url"] == "https://example.org/dataset"
    assert normalized["sha256"] == "a" * 64


@pytest.mark.parametrize("sha256", ["", "a" * 63, "g" * 64])
def test_research_dataset_preview_rejects_malformed_hash(sha256):
    with pytest.raises(ValidationError):
        preview_domain_payload("MP04", {**VALID_DATASET, "sha256": sha256})


def test_research_dataset_preview_rejects_invalid_source_url_and_extra_fields():
    with pytest.raises(ValidationError):
        preview_domain_payload("MP04", {**VALID_DATASET, "source_url": "not-a-url"})
    with pytest.raises(ValidationError):
        preview_domain_payload("MP04", {**VALID_DATASET, "verified_license": True})


def test_research_dataset_preview_limits_keyword_count():
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP04",
            {**VALID_DATASET, "keywords": [f"keyword-{i}" for i in range(31)]},
        )
