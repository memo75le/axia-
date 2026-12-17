from typing import Literal

from pydantic import Field

from ..base import DomainModel


class SafetyPolicyRecord(DomainModel):
    policy_id: str = Field(min_length=2, max_length=80)
    title: str = Field(min_length=3, max_length=160)
    scope: Literal["civil_protection", "cyber_governance", "compliance", "other"]
    review_status: Literal["draft", "under_review", "approved", "retired"]
    owner_reference: str = Field(min_length=3, max_length=80)
