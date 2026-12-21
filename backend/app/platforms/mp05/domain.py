from typing import Literal

from pydantic import Field

from ..base import DomainModel


class CourseDefinition(DomainModel):
    course_id: str = Field(min_length=2, max_length=80)
    title: str = Field(min_length=3, max_length=200)
    language: str = Field(pattern=r"^[a-z]{2}(-[A-Z]{2})?$")
    duration_minutes: int = Field(gt=0, le=100_000)
    level: Literal["introductory", "intermediate", "advanced"]
