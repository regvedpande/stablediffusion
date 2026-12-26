# Diffusion Studio | Stable Diffusion Image Generator

**Python · Diffusers · PyTorch · Gradio**

A configurable text-to-image experiment with a local Gradio interface and command-line generation.

## Local setup

```bash
git clone https://github.com/regvedpande/stablediffusion.git
cd stablediffusion
python -m venv .venv
# Activate the virtual environment
pip install -r requirements.txt
python app/app.py
```

The first generation downloads model weights if they are not cached. CPU generation is supported but can be slow; use a CUDA-enabled environment for GPU generation.

## Command line

```bash
python main.py --prompt "A quiet mountain lake at dawn" --seed 42 --output output/lake.png
```

Set the model and device in [config/config.yaml](config/config.yaml), or override the CLI device with `--device cpu` or `--device cuda`.

| Component | File |
| --- | --- |
| CLI | [main.py](main.py) |
| Gradio interface | [app/app.py](app/app.py) |
| Model settings | [config/config.yaml](config/config.yaml) |
| Exploratory notebook | [notebooks/experiment.ipynb](notebooks/experiment.ipynb) |

Generated output depends on model, compute resources and software versions. Review model-specific license terms before deploying or distributing generated outputs.

[LICENSE](LICENSE)
