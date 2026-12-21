from datetime import datetime

from pydantic import Field, field_validator

from ..base import DomainModel


class AppointmentRequest(DomainModel):
    patient_reference: str = Field(min_length=3, max_length=80)
    provider_reference: str = Field(min_length=3, max_length=80)
    starts_at: datetime
    duration_minutes: int = Field(ge=10, le=180)
    consent_confirmed: bool

    @field_validator("starts_at")
    @classmethod
    def require_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("starts_at must include a timezone")
        return value
