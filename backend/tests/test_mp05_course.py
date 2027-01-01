import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_COURSE = {
    "course_id": "course-demo",
    "title": "Introduction aux sciences",
    "language": "fr",
    "duration_minutes": 60,
    "level": "introductory",
}


def test_course_preview_normalizes_documented_fields():
    component, normalized = preview_domain_payload("MP05", VALID_COURSE)

    assert component == "CourseDefinition"
    assert normalized == VALID_COURSE


@pytest.mark.parametrize("duration", [0, 100_001])
def test_course_preview_rejects_duration_outside_schema(duration):
    with pytest.raises(ValidationError):
        preview_domain_payload("MP05", {**VALID_COURSE, "duration_minutes": duration})


@pytest.mark.parametrize("language", ["FR", "fr-fr", "French"])
def test_course_preview_rejects_unsupported_language_format(language):
    with pytest.raises(ValidationError):
        preview_domain_payload("MP05", {**VALID_COURSE, "language": language})


def test_course_preview_rejects_unknown_certificate_claim_fields():
    with pytest.raises(ValidationError):
        preview_domain_payload("MP05", {**VALID_COURSE, "certificate_issued": True})
