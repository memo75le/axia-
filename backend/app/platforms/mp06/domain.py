from typing import Literal

from pydantic import Field

from ..base import DomainModel


class PropertyListing(DomainModel):
    listing_id: str = Field(min_length=3, max_length=80)
    title: str = Field(min_length=3, max_length=160)
    region_code: str = Field(min_length=2, max_length=40)
    property_type: Literal["land", "house", "apartment", "commercial", "other"]
    area_square_meters: int = Field(gt=0)
    price_units: int = Field(ge=0)
    currency: str = Field(pattern=r"^[A-Z]{3}$")
