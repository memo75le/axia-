import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_ARTIFACT = {
    "model_id": "model-demo",
    "version": "0.1",
    "task": "text",
    "provider": "local",
    "evaluation_score": 0.75,
    "dataset_provenance": "Synthetic test data",
}


@pytest.mark.parametrize("score", [0.0, 0.75, 1.0])
def test_model_artifact_preview_accepts_declared_score_bounds(score):
    component, normalized = preview_domain_payload(
        "MP08",
        {**VALID_ARTIFACT, "evaluation_score": score},
    )

    assert component == "ModelArtifact"
    assert normalized["evaluation_score"] == score


@pytest.mark.parametrize("score", [-0.01, 1.01])
def test_model_artifact_preview_rejects_scores_outside_schema(score):
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP08",
            {**VALID_ARTIFACT, "evaluation_score": score},
        )


def test_model_artifact_preview_rejects_unknown_deployment_claim():
    with pytest.raises(ValidationError):
        preview_domain_payload("MP08", {**VALID_ARTIFACT, "deployed": True})
