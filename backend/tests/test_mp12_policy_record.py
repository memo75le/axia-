import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_POLICY = {
    "policy_id": "policy-demo",
    "title": "Civil protection documentation",
    "scope": "civil_protection",
    "review_status": "draft",
    "owner_reference": "team-reference",
}


def test_policy_record_preview_accepts_documentation_metadata():
    component, normalized = preview_domain_payload("MP12", VALID_POLICY)

    assert component == "SafetyPolicyRecord"
    assert normalized["review_status"] == "draft"


@pytest.mark.parametrize("scope", ["civil_protection", "cyber_governance", "compliance", "other"])
def test_policy_record_preview_accepts_documented_scopes(scope):
    _, normalized = preview_domain_payload("MP12", {**VALID_POLICY, "scope": scope})

    assert normalized["scope"] == scope


def test_policy_record_preview_rejects_unknown_scope_and_action_fields():
    with pytest.raises(ValidationError):
        preview_domain_payload("MP12", {**VALID_POLICY, "scope": "field_operation"})
    with pytest.raises(ValidationError):
        preview_domain_payload("MP12", {**VALID_POLICY, "execute_policy": True})
