"""
FastAPI application entry point.

- CORS middleware for frontend communication
- Static file serving for generated storyboard images
- Health-check endpoint
- SSE generation route
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config import settings
from app.schemas import HealthResponse
from app.routes.generate import router as generate_router

app = FastAPI(
    title="Storyboard & Scene Generator API",
    description="Transform narrative text into AI-generated storyboard images.",
    version="1.0.0",
)

# ---------------------------------------------------------------------------
# CORS — allow the Next.js frontend to call the API
# ---------------------------------------------------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ---------------------------------------------------------------------------
# Static files — serve generated storyboard images
# ---------------------------------------------------------------------------
app.mount(
    "/storyboards",
    StaticFiles(directory=str(settings.STORYBOARD_DIR)),
    name="storyboards",
)

# ---------------------------------------------------------------------------
# Routes
# ---------------------------------------------------------------------------
app.include_router(generate_router)


@app.get("/api/health", response_model=HealthResponse, tags=["health"])
async def health_check():
    """Simple liveness / readiness probe."""
    return HealthResponse()


# ---------------------------------------------------------------------------
# Dev runner
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host=settings.HOST,
        port=settings.PORT,
        reload=True,
    )
