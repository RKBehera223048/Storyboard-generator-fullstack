from diffusers import ZImagePipeline, ZImageTransformer2DModel
from huggingface_hub import hf_hub_download
import torch
import traceback

try:
    repo_id = "jayn7/Z-Image-Turbo-GGUF"
    gguf_file = "z_image_turbo-Q4_K_M.gguf"

    print("Downloading GGUF file...")
    local_file = hf_hub_download(repo_id=repo_id, filename=gguf_file)
    print(f"Downloaded to {local_file}")

    print("Loading transformer...")
    transformer = ZImageTransformer2DModel.from_single_file(
        local_file,
        torch_dtype=torch.bfloat16
    )
    print("Transformer loaded.")

    print("Loading pipeline...")
    pipeline = ZImagePipeline.from_pretrained(
        "Tongyi-MAI/Z-Image-Turbo",
        transformer=transformer,
        torch_dtype=torch.bfloat16
    )
    print("Pipeline loaded.")
except Exception as e:
    print("CRASHED:")
    traceback.print_exc()
