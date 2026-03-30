"""
Application configuration with environment variable overrides.
"""

import os
from pathlib import Path


class Settings:
    """Central settings for the Storyboard Generator backend."""

    # --- Ollama ---
    OLLAMA_BASE_URL: str = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    OLLAMA_PREFERRED_MODELS: list[str] = [
        "llama3.2",
        "llama3.2:latest",
        "llama3",
        "llama3:latest",
        "qwen2.5-coder:latest",
    ]

    # --- Diffusers / Image Generation ---
    MODEL_ID: str = "Tongyi-MAI/Z-Image-Turbo"
    GGUF_REPO: str = "jayn7/Z-Image-Turbo-GGUF"
    GGUF_FILE: str = "z_image_turbo-Q4_K_M.gguf"
    INFERENCE_STEPS: int = int(os.getenv("INFERENCE_STEPS", "9"))
    GUIDANCE_SCALE: float = float(os.getenv("GUIDANCE_SCALE", "0.0"))

    # --- Storage ---
    BASE_DIR: Path = Path(__file__).resolve().parent.parent
    STORYBOARD_DIR: Path = BASE_DIR / "storyboards"

    # --- CORS ---
    CORS_ORIGINS: list[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://frontend:3000",
        "*",
    ]

    # --- Server ---
    HOST: str = "0.0.0.0"
    PORT: int = int(os.getenv("PORT", "8000"))


settings = Settings()

# Ensure storyboard directory exists
settings.STORYBOARD_DIR.mkdir(parents=True, exist_ok=True)
