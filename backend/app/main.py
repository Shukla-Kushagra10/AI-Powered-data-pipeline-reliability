
from fastapi import FastAPI

from backend.app.api.pipelines import router as pipeline_router


app = FastAPI(
    title="AI-Powered Data Pipeline Reliability Platform",
    description="A platform for monitoring data pipelines, detecting anomalies, and predicting pipeline failures.",
    version="1.0.0",
)


app.include_router(pipeline_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to the AI-Powered Data Pipeline Reliability Platform!",
        "status": "running",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "AI-Powered Data Pipeline Reliability Platform",
    }
