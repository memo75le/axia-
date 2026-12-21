from typing import Literal

from pydantic import Field

from ..base import DomainModel


class ApiProduct(DomainModel):
    product_id: str = Field(min_length=2, max_length=80)
    name: str = Field(min_length=3, max_length=160)
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    base_path: str = Field(pattern=r"^/[A-Za-z0-9/_{}.-]*$")
    authentication: Literal["required", "public"]
    scopes: list[str] = Field(default_factory=list, max_length=40)
