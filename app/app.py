"""Interactive image generation interface."""
from pathlib import Path
import gradio as gr
import torch
import yaml
from diffusers import DiffusionPipeline

ROOT = Path(__file__).resolve().parents[1]
pipeline = None


def generate_image(prompt):
    global pipeline
    if not prompt or not prompt.strip():
        raise gr.Error("Enter a text prompt to generate an image.")
    if pipeline is None:
        with (ROOT / "config" / "config.yaml").open(encoding="utf-8") as file:
            config = yaml.safe_load(file) or {}
        model = config.get("model_name", "stable-diffusion-v1-5/stable-diffusion-v1-5")
        device = config.get("device", "cuda" if torch.cuda.is_available() else "cpu")
        if device == "cuda" and not torch.cuda.is_available():
            raise gr.Error("CUDA is unavailable. Set device to cpu in config/config.yaml.")
        dtype = torch.float16 if device == "cuda" else torch.float32
        pipeline = DiffusionPipeline.from_pretrained(model, torch_dtype=dtype).to(device)
    return pipeline(prompt.strip()).images[0]


if __name__ == "__main__":
    interface = gr.Interface(
        fn=generate_image,
        inputs=gr.Textbox(label="Image prompt", lines=3, placeholder="A quiet mountain lake at dawn"),
        outputs=gr.Image(label="Generated image"),
        title="Diffusion Studio",
        description="A local text-to-image experiment. The first generation loads model weights and may take longer.",
    )
    interface.launch()
