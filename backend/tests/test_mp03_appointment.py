import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_REQUEST = {
    "patient_reference": "patient-demo",
    "provider_reference": "provider-demo",
    "starts_at": "2027-01-02T10:00:00+00:00",
    "duration_minutes": 30,
    "consent_confirmed": True,
}


def test_appointment_preview_normalizes_timezone_aware_request():
    component, normalized = preview_domain_payload("MP03", VALID_REQUEST)

    assert component == "AppointmentRequest"
    assert normalized["starts_at"] == "2027-01-02T10:00:00Z"
    assert normalized["duration_minutes"] == 30


@pytest.mark.parametrize("duration", [9, 181])
def test_appointment_preview_rejects_duration_outside_contract(duration):
    with pytest.raises(ValidationError):
        preview_domain_payload(
            "MP03",
            {**VALID_REQUEST, "duration_minutes": duration},
        )


def test_appointment_preview_rejects_naive_datetime():
    with pytest.raises(ValidationError, match="timezone"):
        preview_domain_payload(
            "MP03",
            {**VALID_REQUEST, "starts_at": "2027-01-02T10:00:00"},
        )


def test_appointment_preview_requires_consent_indicator():
    request = {key: value for key, value in VALID_REQUEST.items() if key != "consent_confirmed"}

    with pytest.raises(ValidationError):
        preview_domain_payload("MP03", request)
