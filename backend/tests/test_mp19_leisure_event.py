import pytest
from pydantic import ValidationError

from app.platforms.domain_registry import preview_domain_payload


VALID_EVENT = {
    "event_id": "event-demo",
    "name": "Synthetic community event",
    "venue_reference": "venue-demo",
    "starts_at": "2027-01-03T10:00:00+00:00",
    "ends_at": "2027-01-03T12:00:00+00:00",
    "capacity": 100,
    "accessible": True,
}


def test_leisure_event_preview_normalizes_valid_interval():
    component, normalized = preview_domain_payload("MP19", VALID_EVENT)

    assert component == "LeisureEvent"
    assert normalized["starts_at"] == "2027-01-03T10:00:00Z"
    assert normalized["ends_at"] == "2027-01-03T12:00:00Z"


@pytest.mark.parametrize(
    "changes",
    [
        {"starts_at": "2027-01-03T10:00:00"},
        {"ends_at": "2027-01-03T10:00:00+00:00"},
        {"capacity": 0},
    ],
)
def test_leisure_event_preview_rejects_invalid_time_or_capacity(changes):
    with pytest.raises(ValidationError):
        preview_domain_payload("MP19", {**VALID_EVENT, **changes})
