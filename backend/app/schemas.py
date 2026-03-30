"""
Pydantic models for request/response validation.
"""

from pydantic import BaseModel, Field


class StoryRequest(BaseModel):
    """Request body for the story generation endpoint."""
    story: str = Field(
        ...,
        min_length=10,
        max_length=50000,
        description="The narrative text to transform into a storyboard.",
        json_schema_extra={"example": "Once upon a time in a cyberpunk metropolis..."},
    )


class SceneResult(BaseModel):
    """A single scene extracted by the LLM."""
    scene_number: int
    visual_prompt: str
    image_url: str | None = None


class HealthResponse(BaseModel):
    """Health check response."""
    status: str = "ok"
    version: str = "1.0.0"
    service: str = "storyboard-generator-api"
