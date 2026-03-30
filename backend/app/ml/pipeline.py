"""
Singleton lazy-loader for the diffusers image-generation pipeline.

Retains all ML constraints from the original app:
  - GGUFQuantizationConfig with compute_dtype=bfloat16
  - Pipeline dtype=bfloat16
  - CPU offloading enabled
  - 9 inference steps, guidance_scale=0.0
"""

from __future__ import annotations

import threading
from typing import TYPE_CHECKING

import torch
from diffusers import ZImagePipeline, ZImageTransformer2DModel, GGUFQuantizationConfig
from huggingface_hub import hf_hub_download

from app.config import settings

if TYPE_CHECKING:
    from PIL import Image


_pipeline: ZImagePipeline | None = None
_lock = threading.Lock()


def get_pipeline() -> ZImagePipeline:
    """
    Returns the singleton ZImagePipeline instance.
    Thread-safe: only one thread will ever build the pipeline.
    """
    global _pipeline
    if _pipeline is not None:
        return _pipeline

    with _lock:
        # Double-check after acquiring lock
        if _pipeline is not None:
            return _pipeline

        print("[pipeline] Downloading GGUF file...")
        local_file = hf_hub_download(
            repo_id=settings.GGUF_REPO,
            filename=settings.GGUF_FILE,
        )
        print(f"[pipeline] GGUF downloaded to: {local_file}")

        print("[pipeline] Loading transformer with GGUF quantization (bfloat16)...")
        transformer = ZImageTransformer2DModel.from_single_file(
            local_file,
            quantization_config=GGUFQuantizationConfig(compute_dtype=torch.bfloat16),
            dtype=torch.bfloat16,
        )

        print("[pipeline] Loading full ZImagePipeline...")
        pipe = ZImagePipeline.from_pretrained(
            settings.MODEL_ID,
            transformer=transformer,
            dtype=torch.bfloat16,
        )
        pipe.enable_model_cpu_offload()

        _pipeline = pipe
        print("[pipeline] ✅ Model loaded successfully.")
        return _pipeline


def generate_image(prompt: str) -> "Image.Image":
    """
    Generate a single image from a text prompt.
    Uses the turbo settings: 9 inference steps, guidance_scale=0.0.
    """
    pipe = get_pipeline()
    result = pipe(
        prompt,
        num_inference_steps=settings.INFERENCE_STEPS,
        guidance_scale=settings.GUIDANCE_SCALE,
    )
    return result.images[0]
