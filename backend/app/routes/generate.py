"""
SSE-streaming endpoint for storyboard generation.

POST /api/generate-story
  - Accepts: StoryRequest JSON body
  - Returns: text/event-stream with real-time progress events

Event types:
  status   — human-readable status message
  scenes   — JSON array of extracted scenes
  progress — current scene index / total
  image    — scene_number + image_url of a finished image
  complete — all done, total count
  error    — something went wrong
"""

from __future__ import annotations

import asyncio
import json
import os
from datetime import datetime

from fastapi import APIRouter, HTTPException
from fastapi.responses import StreamingResponse

from app.config import settings
from app.schemas import StoryRequest
from app.ml.scenes import extract_scenes
from app.ml.pipeline import generate_image

router = APIRouter(prefix="/api", tags=["generation"])


def _sse(event: str, data) -> str:
    """Format a single SSE message."""
    payload = json.dumps(data) if not isinstance(data, str) else data
    return f"event: {event}\ndata: {payload}\n\n"


async def _generate_stream(story: str):
    """
    Async generator that yields SSE events as it processes the story.
    Heavy ML work is delegated to threads via asyncio.to_thread().
    """

    # --- Step 1: Scene extraction ---
    yield _sse("status", "Extracting scenes from your story...")
    try:
        scenes = await asyncio.to_thread(extract_scenes, story)
    except Exception as e:
        yield _sse("error", f"Scene extraction failed: {e}")
        return

    if not scenes:
        yield _sse("error", "Could not extract any scenes from the story. Try a more detailed narrative.")
        return

    yield _sse("scenes", scenes)
    yield _sse("status", f"Found {len(scenes)} scenes. Starting image generation...")

    # --- Step 2: Create output directory ---
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = settings.STORYBOARD_DIR / timestamp
    output_dir.mkdir(parents=True, exist_ok=True)

    total = len(scenes)
    completed = 0

    # --- Step 3: Generate images one by one ---
    for scene in scenes:
        prompt = scene.get("visual_prompt", "")
        scene_num = scene.get("scene_number", completed + 1)

        if not prompt:
            continue

        yield _sse("progress", {
            "current": completed + 1,
            "total": total,
            "scene_number": scene_num,
            "prompt": prompt,
        })

        try:
            image = await asyncio.to_thread(generate_image, prompt)

            # Save the image
            safe_prompt = "".join(c if c.isalnum() else "_" for c in prompt[:30])
            filename = f"scene_{scene_num}_{safe_prompt}.png"
            filepath = output_dir / filename
            image.save(str(filepath))

            # Build the public URL (served via StaticFiles mount)
            image_url = f"/storyboards/{timestamp}/{filename}"

            yield _sse("image", {
                "scene_number": scene_num,
                "visual_prompt": prompt,
                "image_url": image_url,
            })
            completed += 1

        except Exception as e:
            print(f"[generate] Error generating image for scene {scene_num}: {e}")
            import traceback
            traceback.print_exc()
            yield _sse("error", f"Image generation failed for scene {scene_num}: {e}")

    yield _sse("complete", {"total_images": completed, "folder": timestamp})


@router.post("/generate-story")
async def generate_story(request: StoryRequest):
    """
    Start storyboard generation and stream progress via SSE.
    """
    return StreamingResponse(
        _generate_stream(request.story),
        media_type="text/event-stream",
        headers={
            "Cache-Control": "no-cache",
            "Connection": "keep-alive",
            "X-Accel-Buffering": "no",  # Disable nginx buffering if behind proxy
        },
    )
