from typing import Literal

from pydantic import Field

from ..base import DomainModel


class InsuranceProduct(DomainModel):
    product_code: str = Field(min_length=2, max_length=40)
    name: str = Field(min_length=2, max_length=160)
    category: Literal["health", "life", "motorcycle", "shop", "other"]
    premium_units: int = Field(gt=0)
    coverage_limit_units: int = Field(gt=0)
    billing_period: Literal["monthly", "annual"]
    currency: str = Field(pattern=r"^[A-Z]{3}$")
