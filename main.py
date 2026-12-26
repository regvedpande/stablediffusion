"""Command-line Stable Diffusion image generation."""
import argparse
from pathlib import Path

import torch
import yaml
from diffusers import DiffusionPipeline


ROOT = Path(__file__).resolve().parent


def load_config(config_path=ROOT / "config" / "config.yaml"):
    with Path(config_path).open(encoding="utf-8") as file:
        return yaml.safe_load(file) or {}


def generate_image(prompt, model_name, device, seed=None):
    if device == "cuda" and not torch.cuda.is_available():
        raise RuntimeError("CUDA is unavailable. Choose --device cpu.")
    dtype = torch.float16 if device == "cuda" else torch.float32
    pipeline = DiffusionPipeline.from_pretrained(model_name, torch_dtype=dtype).to(device)
    kwargs = {}
    if seed is not None:
        kwargs["generator"] = torch.Generator(device=device).manual_seed(seed)
    return pipeline(prompt, **kwargs).images[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--prompt", required=True)
    parser.add_argument("--device", choices=("cpu", "cuda"))
    parser.add_argument("--seed", type=int)
    parser.add_argument("--output", type=Path, default=ROOT / "output" / "generated_image.png")
    args = parser.parse_args()
    if not args.prompt.strip():
        parser.error("Prompt cannot be empty.")
    config = load_config()
    device = args.device or config.get("device", "cuda" if torch.cuda.is_available() else "cpu")
    model = config.get("model_name", "stable-diffusion-v1-5/stable-diffusion-v1-5")
    image = generate_image(args.prompt, model, device, args.seed)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    image.save(args.output)
    print(f"Image saved to {args.output}")


if __name__ == "__main__":
    main()
