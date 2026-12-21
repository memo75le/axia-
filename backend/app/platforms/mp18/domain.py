from typing import Literal

from pydantic import Field

from ..base import DomainModel


class Community(DomainModel):
    community_id: str = Field(min_length=2, max_length=80)
    name: str = Field(min_length=3, max_length=120)
    visibility: Literal["public", "private", "unlisted"]
    moderation_mode: Literal["open", "review_required", "invite_only"]
    owner_reference: str = Field(min_length=3, max_length=80)
