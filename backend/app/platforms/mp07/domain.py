from typing import Literal

from pydantic import Field, field_validator

from ..base import DomainModel


class ApiProduct(DomainModel):
    product_id: str = Field(min_length=2, max_length=80)
    name: str = Field(min_length=3, max_length=160)
    version: str = Field(pattern=r"^\d+\.\d+\.\d+$")
    base_path: str = Field(pattern=r"^/[A-Za-z0-9/_{}.-]*$")
    authentication: Literal["required", "public"]
    scopes: list[str] = Field(default_factory=list, max_length=40)

    @field_validator("base_path")
    @classmethod
    def reject_parent_path_segments(cls, value: str) -> str:
        if ".." in value.split("/"):
            raise ValueError("base_path must not contain parent path segments")
        return value
