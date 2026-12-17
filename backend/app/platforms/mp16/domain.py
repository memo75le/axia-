from typing import Literal

from pydantic import Field

from ..base import DomainModel
from .marketplace import Listing, Marketplace


class TemporaryListing(DomainModel):
    seller_id: str = Field(min_length=3, max_length=80)
    title: str = Field(min_length=1, max_length=160)
    description: str = Field(default="", max_length=5_000)
    price_units: int = Field(ge=0)
    currency: str = Field(pattern=r"^[A-Z]{3}$")
    duration_days: Literal[7, 15, 30]

    def create_in(self, marketplace: Marketplace) -> Listing:
        return marketplace.create_listing(**self.model_dump())
