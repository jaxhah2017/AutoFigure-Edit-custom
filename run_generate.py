from __future__ import annotations

import os
import shutil
from pathlib import Path

from autofigure2 import method_to_svg


BASE_DIR = Path(__file__).resolve().parent

# Edit these values before running.
PROMPT_FILE = BASE_DIR / "local_prompt.md"
OUTPUT_DIR = BASE_DIR / "outputs" / "local_run"
FINAL_COPY_PATH = BASE_DIR / "generated_figure.png"

PROVIDER = "custom_openai"
BASE_URL = "https://your-api.example/v1"
API_KEY = os.environ.get("AUTOFIGURE_API_KEY", "")
IMAGE_MODEL = "gpt-image-1"
SVG_MODEL = None

REFERENCE_IMAGE_PATH = None
STOP_AFTER = 1


def main() -> None:
    if not PROMPT_FILE.is_file():
        raise FileNotFoundError(
            f"Prompt file not found: {PROMPT_FILE}. Create your own local prompt file first."
        )
    if not API_KEY:
        raise ValueError("Missing API key. Set AUTOFIGURE_API_KEY in your environment.")
    if PROVIDER == "custom_openai" and "your-api.example" in BASE_URL:
        raise ValueError("Please update BASE_URL in run_generate.py before running.")

    method_text = PROMPT_FILE.read_text(encoding="utf-8")

    result = method_to_svg(
        method_text=method_text,
        output_dir=str(OUTPUT_DIR),
        api_key=API_KEY,
        base_url=BASE_URL,
        provider=PROVIDER,
        image_gen_model=IMAGE_MODEL,
        svg_gen_model=SVG_MODEL,
        stop_after=STOP_AFTER,
        reference_image_path=str(REFERENCE_IMAGE_PATH) if REFERENCE_IMAGE_PATH else None,
    )

    figure_path = result.get("figure_path")
    if figure_path and STOP_AFTER == 1:
        shutil.copyfile(figure_path, FINAL_COPY_PATH)
        print(f"Copied image to: {FINAL_COPY_PATH}")


if __name__ == "__main__":
    main()
