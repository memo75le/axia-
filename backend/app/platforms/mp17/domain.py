from pydantic import Field, HttpUrl

from ..base import DomainModel


class PublicService(DomainModel):
    service_code: str = Field(min_length=2, max_length=80)
    name: str = Field(min_length=3, max_length=160)
    agency: str = Field(min_length=2, max_length=120)
    description: str = Field(min_length=10, max_length=2_000)
    public_url: HttpUrl
    accessibility_contact: str | None = Field(default=None, max_length=160)
