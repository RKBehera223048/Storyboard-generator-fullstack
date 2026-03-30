import sys
from diffusers import ZImagePipeline, ZImageTransformer2DModel
from huggingface_hub import hf_hub_download
import torch
import traceback

print("Starting test...")
sys.stdout.flush()

try:
    repo_id = "jayn7/Z-Image-Turbo-GGUF"
    gguf_file = "z_image_turbo-Q4_K_M.gguf"

    print("Downloading GGUF file...")
    sys.stdout.flush()
    local_file = hf_hub_download(repo_id=repo_id, filename=gguf_file)
    print(f"Downloaded to {local_file}")
    sys.stdout.flush()

    print("Loading transformer...")
    sys.stdout.flush()
    transformer = ZImageTransformer2DModel.from_single_file(
        local_file,
        config="Tongyi-MAI/Z-Image-Turbo",
        subfolder="transformer",
        low_cpu_mem_usage=False,
        ignore_mismatched_sizes=True,
        torch_dtype=torch.bfloat16
    )
    print("Transformer loaded.")
    sys.stdout.flush()

    print("Loading pipeline...")
    sys.stdout.flush()
    pipeline = ZImagePipeline.from_pretrained(
        "Tongyi-MAI/Z-Image-Turbo",
        transformer=transformer,
        torch_dtype=torch.bfloat16
    )
    print("SUCCESS! Pipeline loaded.")
    sys.stdout.flush()
except Exception as e:
    print("CRASHED:")
    traceback.print_exc()
    sys.stdout.flush()
print("End of script.")
sys.stdout.flush()
