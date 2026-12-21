from datetime import datetime

from pydantic import Field, field_validator

from ..base import DomainModel


class LeisureEvent(DomainModel):
    event_id: str = Field(min_length=2, max_length=80)
    name: str = Field(min_length=3, max_length=160)
    venue_reference: str = Field(min_length=2, max_length=100)
    starts_at: datetime
    ends_at: datetime
    capacity: int = Field(gt=0)
    accessible: bool

    @field_validator("starts_at", "ends_at")
    @classmethod
    def require_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("event timestamps must include a timezone")
        return value

    @field_validator("ends_at")
    @classmethod
    def require_end_after_start(cls, value: datetime, info):
        starts_at = info.data.get("starts_at")
        if starts_at is not None and value <= starts_at:
            raise ValueError("ends_at must be after starts_at")
        return value
