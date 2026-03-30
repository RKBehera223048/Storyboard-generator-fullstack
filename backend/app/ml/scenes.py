"""
Scene extraction via Ollama local LLM.

Sends the user's narrative to Ollama and parses the returned JSON
array of scene objects.
"""

from __future__ import annotations

import json

import ollama as ollama_client

from app.config import settings


def get_best_ollama_model() -> str:
    """
    Auto-detect the best available Ollama model on the system.
    Prefers models in the order specified by settings.OLLAMA_PREFERRED_MODELS.
    Falls back to the first available model.
    """
    try:
        models_data = ollama_client.list()
        available_models = [m.model for m in models_data.models]
        print(f"[scenes] Available Ollama models: {available_models}")

        if not available_models:
            raise RuntimeError(
                "No Ollama models found! Run:  ollama pull llama3.2"
            )

        for preferred in settings.OLLAMA_PREFERRED_MODELS:
            if preferred in available_models:
                return preferred

        return available_models[0]

    except RuntimeError:
        raise
    except Exception as e:
        print(f"[scenes] Error listing Ollama models: {e}")
        raise RuntimeError(
            f"Cannot find an Ollama model. Run:  ollama pull llama3.2\n"
            f"Original error: {e}"
        )


def extract_scenes(story: str) -> list[dict]:
    """
    Use Ollama to break a narrative into a sequence of visual scenes.

    Returns a list of dicts like:
        [{"scene_number": 1, "visual_prompt": "..."}, ...]
    """
    model_name = get_best_ollama_model()
    print(f"[scenes] Using Ollama model: {model_name}")

    prompt = f"""
You are an expert storyboard artist. Break down the following story into a series of highly visual scenes.
For each scene, provide a 'scene_number' and a highly descriptive 'visual_prompt' that can be used to generate an image.
Format your response as a valid JSON array of objects. Do not include any other text besides the JSON code block.
Example format:
```json
[
  {{"scene_number": 1, "visual_prompt": "A wide shot of a futuristic city skyline at dusk, neon lights reflecting on wet streets."}},
  {{"scene_number": 2, "visual_prompt": "A close up of a cybernetic protagonist looking determinedly into the camera."}}
]
```

Story:
{story}
"""

    try:
        response = ollama_client.chat(
            model=model_name,
            messages=[{"role": "user", "content": prompt}],
        )
        content = response["message"]["content"]
        print(f"[scenes] Raw Ollama response:\n{content}")

        # Parse JSON from potential markdown code fences
        if "```json" in content:
            content = content.split("```json")[-1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[1].split("```")[0].strip()

        scenes = json.loads(content)
        return scenes

    except json.JSONDecodeError as e:
        print(f"[scenes] JSON parse error: {e}")
        return []
    except Exception as e:
        print(f"[scenes] Error extracting scenes: {e}")
        import traceback
        traceback.print_exc()
        return []
