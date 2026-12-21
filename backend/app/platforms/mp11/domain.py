from typing import Literal

from pydantic import Field

from ..base import DomainModel


class SolarKit(DomainModel):
    kit_id: str = Field(min_length=2, max_length=80)
    rated_power_watts: Literal[150, 500]
    availability: Literal["planned", "available", "unavailable"]
    region_code: str = Field(min_length=2, max_length=40)
    notes: str = Field(default="", max_length=500)
