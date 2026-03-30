import sys
from diffusers import ZImagePipeline
import torch
import traceback

print("Starting pipeline test...")
sys.stdout.flush()

try:
    print("Loading pipeline directly...")
    sys.stdout.flush()
    # Or using the local_file if hf:// doesn't work
    from huggingface_hub import hf_hub_download
    local_file = hf_hub_download(repo_id="jayn7/Z-Image-Turbo-GGUF", filename="z_image_turbo-Q4_K_M.gguf")
    
    pipeline = ZImagePipeline.from_single_file(
        local_file,
        torch_dtype=torch.bfloat16
    )
    print("SUCCESS! Pipeline loaded directly.")
    sys.stdout.flush()
except Exception as e:
    print("CRASHED:")
    traceback.print_exc()
    sys.stdout.flush()
print("End of pipeline script.")
sys.stdout.flush()
