
from pydantic import BaseModel, Field


class PipelineCreate(BaseModel):
    name: str = Field(
        ...,
        min_length=3,
        max_length=100,
        description="Name of the data pipeline"
    )

    description: str | None = Field(
        default=None,
        max_length=500,
        description="Description of the data pipeline"
    )


class PipelineResponse(BaseModel):
    message: str
    pipeline: PipelineCreate
