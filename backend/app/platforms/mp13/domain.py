from datetime import date
from typing import Literal

from pydantic import Field

from ..base import DomainModel


class CropPlan(DomainModel):
    crop_id: str = Field(min_length=2, max_length=80)
    crop_name: str = Field(min_length=2, max_length=120)
    region_code: str = Field(min_length=2, max_length=40)
    season: Literal["main", "short", "dry", "other"]
    planting_date: date
    area_hectares: float = Field(gt=0, le=100_000)
