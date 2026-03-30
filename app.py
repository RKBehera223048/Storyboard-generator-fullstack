import os
import json
from datetime import datetime
import gradio as gr
import ollama
import torch
from diffusers import ZImagePipeline, ZImageTransformer2DModel, GGUFQuantizationConfig

_pipeline = None

def get_pipeline():
    global _pipeline
    if _pipeline is None:
        print("Lazy loading Image Generation Model...")
        model_id = "Tongyi-MAI/Z-Image-Turbo"
        gguf_file = "z_image_turbo-Q4_K_M.gguf"
        repo_id = "jayn7/Z-Image-Turbo-GGUF"

        from huggingface_hub import hf_hub_download
        print("Downloading GGUF file...")
        local_file = hf_hub_download(repo_id=repo_id, filename=gguf_file)

        print("Loading local transformer...")
        transformer = ZImageTransformer2DModel.from_single_file(
            local_file,
            quantization_config=GGUFQuantizationConfig(compute_dtype=torch.bfloat16),
            dtype=torch.bfloat16,
        )

        print("Loading full pipeline...")
        _pipeline = ZImagePipeline.from_pretrained(
            model_id,
            transformer=transformer,
            dtype=torch.bfloat16,
        )
        _pipeline.enable_model_cpu_offload()
        print("Model Loaded Successfully.")
    return _pipeline

def get_best_ollama_model():
    try:
        models_data = ollama.list()
        available_models = [m.model for m in models_data.models]
        print(f"Available Ollama models: {available_models}")
        if not available_models:
            raise RuntimeError("No Ollama models found! Run: ollama pull llama3.2")
        for m in ['llama3.2', 'llama3.2:latest', 'llama3', 'llama3:latest', 'qwen2.5-coder:latest']:
            if m in available_models:
                return m
        return available_models[0]
    except RuntimeError:
        raise
    except Exception as e:
        print(f"Error listing ollama models: {e}")
        raise RuntimeError(f"Cannot find an Ollama model. Run: ollama pull llama3.2\nOriginal error: {e}")

def generate_scenes(story):
    """
    Sends narrative text to Ollama and expects a JSON array of scenes.
    """
    model_name = get_best_ollama_model()
    print(f"Using Ollama model: {model_name}")
    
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
        response = ollama.chat(model=model_name, messages=[
            {
                'role': 'user',
                'content': prompt
            }
        ])
        content = response['message']['content']
        print(f"Raw Ollama Response:\n{content}")
        
        if "```json" in content:
            content = content.split("```json")[-1].split("```")[0].strip()
        elif "```" in content:
            content = content.split("```")[-1].split("```")[0].strip()
            
        scenes = json.loads(content)
        return scenes
    except Exception as e:
        print(f"Error parsing scenes: {e}")
        import traceback
        traceback.print_exc()
        return []

def process_storyboard(story):
    scenes = generate_scenes(story)
    
    if not scenes:
        return []

    # Create timestamped folder
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_dir = os.path.join(os.getcwd(), "storyboards", timestamp)
    os.makedirs(output_dir, exist_ok=True)
    
    generated_images = []
    
    for scene in scenes:
        prompt = scene.get('visual_prompt', '')
        if not prompt:
            continue
            
        print(f"Generating image for Scene {scene.get('scene_number')}: {prompt}")
        
        # Generation step using diffusers. Setting num_inference_steps=8 for turbo
        try:
            pipe = get_pipeline()
            image = pipe(
                prompt,
                num_inference_steps=9,
                guidance_scale=0.0,
            ).images[0]
            
            # Save image
            idx = scene.get('scene_number')
            # Create a safe filename fragment from the prompt
            safe_prompt = "".join(c if c.isalnum() else "_" for c in prompt[:30])
            filename = f"scene_{idx}_{safe_prompt}.png"
            filepath = os.path.join(output_dir, filename)
            image.save(filepath)
            
            # Collect for UI (tuple of path and caption for Gradio Gallery)
            generated_images.append((filepath, f"Scene {idx}: {prompt}"))
        except Exception as e:
            print(f"Error generating image: {e}")
            import traceback
            traceback.print_exc()
            
    return generated_images

# Gradio Interface Construction
with gr.Blocks(title="Storyboard Generator", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🎬 Storyboard and Scene Generator")
    gr.Markdown("Enter your narrative text below. The AI will segment it into scenes and synthesize matching storyboard frames.")
    
    with gr.Row():
        with gr.Column(scale=1):
            story_input = gr.Textbox(
                lines=10, 
                label="Narrative Text", 
                placeholder="Once upon a time in a cyberpunk metropolis..."
            )
            generate_btn = gr.Button("Generate Storyboard", variant="primary")
        
        with gr.Column(scale=2):
            gallery = gr.Gallery(
                label="Generated Storyboard", 
                show_label=True, 
                elem_id="gallery", 
                columns=2, 
                height="auto"
            )
            
    generate_btn.click(fn=process_storyboard, inputs=story_input, outputs=gallery)

if __name__ == "__main__":
    demo.launch(server_name="127.0.0.1", server_port=7860)
