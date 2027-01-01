import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_COMMUNITY = {
    "community_id": "community-demo",
    "name": "Synthetic gardening group",
    "visibility": "private",
    "moderation_mode": "review_required",
    "owner_reference": "owner-reference",
}


@pytest.mark.parametrize("visibility", ["public", "private", "unlisted"])
def test_community_preview_accepts_documented_visibility(visibility):
    component, normalized = preview_domain_payload(
        "MP18",
        {**VALID_COMMUNITY, "visibility": visibility},
    )

    assert component == "Community"
    assert normalized["visibility"] == visibility


def test_community_preview_rejects_unknown_moderation_and_member_data_fields():
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP18",
            {**VALID_COMMUNITY, "moderation_mode": "automated_ban"},
        )
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP18",
            {**VALID_COMMUNITY, "member_emails": ["person@example.org"]},
        )
