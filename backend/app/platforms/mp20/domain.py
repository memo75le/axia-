from datetime import datetime

from pydantic import Field, field_validator

from ..base import DomainModel


class ExplorationCollection(DomainModel):
    collection_id: str = Field(min_length=2, max_length=80)
    title: str = Field(min_length=3, max_length=200)
    license_id: str = Field(min_length=2, max_length=80)
    bbox: tuple[float, float, float, float]
    temporal_start: datetime
    temporal_end: datetime

    @field_validator("bbox")
    @classmethod
    def validate_bbox(cls, value: tuple[float, float, float, float]):
        west, south, east, north = value
        if not (-180 <= west < east <= 180):
            raise ValueError("bbox longitude bounds are invalid")
        if not (-90 <= south < north <= 90):
            raise ValueError("bbox latitude bounds are invalid")
        return value

    @field_validator("temporal_start", "temporal_end")
    @classmethod
    def require_timezone(cls, value: datetime) -> datetime:
        if value.tzinfo is None or value.utcoffset() is None:
            raise ValueError("temporal bounds must include a timezone")
        return value

    @field_validator("temporal_end")
    @classmethod
    def require_end_after_start(cls, value: datetime, info):
        starts_at = info.data.get("temporal_start")
        if starts_at is not None and value <= starts_at:
            raise ValueError("temporal_end must be after temporal_start")
        return value
