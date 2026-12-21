from typing import Literal

from pydantic import Field

from ..base import DomainModel


class ModelArtifact(DomainModel):
    model_id: str = Field(min_length=2, max_length=80)
    version: str = Field(min_length=1, max_length=40)
    task: Literal["text", "vision", "embedding", "classification", "other"]
    provider: str = Field(min_length=2, max_length=80)
    evaluation_score: float = Field(ge=0, le=1)
    dataset_provenance: str = Field(min_length=3, max_length=240)
