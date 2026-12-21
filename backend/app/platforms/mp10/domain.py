from datetime import datetime
from typing import Literal

from pydantic import Field, field_validator

from ..base import DomainModel


class IndustrialAsset(DomainModel):
    asset_reference: str = Field(min_length=3, max_length=80)
    site_reference: str = Field(min_length=2, max_length=80)
    status: Literal["active", "maintenance", "offline"]
    last_observed_at: datetime | None = None

    @field_validator("last_observed_at")
    @classmethod
    def require_timezone(cls, value: datetime | None) -> datetime | None:
        if value is not None and (value.tzinfo is None or value.utcoffset() is None):
            raise ValueError("last_observed_at must include a timezone")
        return value
