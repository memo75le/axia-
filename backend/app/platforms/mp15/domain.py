from datetime import datetime
from typing import Literal

from pydantic import Field, field_validator

from ..base import DomainModel


class MediaArticle(DomainModel):
    article_id: str = Field(min_length=2, max_length=80)
    title: str = Field(min_length=3, max_length=240)
    author_reference: str = Field(min_length=2, max_length=80)
    rights_statement: str = Field(min_length=3, max_length=200)
    language: str = Field(pattern=r"^[a-z]{2}(-[A-Z]{2})?$")
    publication_status: Literal["draft", "review", "published", "withdrawn"]
    published_at: datetime | None = None

    @field_validator("published_at")
    @classmethod
    def require_timezone(cls, value: datetime | None) -> datetime | None:
        if value is not None and (value.tzinfo is None or value.utcoffset() is None):
            raise ValueError("published_at must include a timezone")
        return value
