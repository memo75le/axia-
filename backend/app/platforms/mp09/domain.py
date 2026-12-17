from typing import Literal

from pydantic import Field

from ..base import DomainModel


class ConnectorDefinition(DomainModel):
    connector_id: str = Field(min_length=2, max_length=80)
    provider: str = Field(min_length=2, max_length=100)
    status: Literal["planned", "connected", "disabled"]
    capabilities: list[str] = Field(default_factory=list, max_length=40)
    credential_reference: str | None = Field(
        default=None,
        pattern=r"^secret://[A-Za-z0-9/_-]+$",
    )
