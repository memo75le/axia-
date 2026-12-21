from pydantic import Field, HttpUrl

from ..base import DomainModel


class ResearchDataset(DomainModel):
    title: str = Field(min_length=3, max_length=200)
    source_url: HttpUrl
    license_id: str = Field(min_length=2, max_length=80)
    sha256: str = Field(pattern=r"^[a-fA-F0-9]{64}$")
    keywords: list[str] = Field(default_factory=list, max_length=30)
