
from fastapi import APIRouter

from backend.app.schemas.pipeline import PipelineCreate, PipelineResponse


router = APIRouter(
    prefix="/pipelines",
    tags=["Pipelines"]
)


@router.post("/", response_model=PipelineResponse)
def create_pipeline(pipeline: PipelineCreate):
    return {
        "message": "Pipeline registration request received successfully",
        "pipeline": pipeline.model_dump()
    }
