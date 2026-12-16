"""Configuration defaults for the Julia set renderer."""

from __future__ import annotations

from pathlib import Path

from fractal_core import BBox, ImageSize

DEFAULT_BBOX = BBox(-1.6, 1.6, -1.2, 1.2)
DEFAULT_SIZE = ImageSize(1600, 1200)
DEFAULT_SEED = complex(-0.7, 0.27015)
MAX_ITER = 256
OUT_PATH = Path("gallery/julia.png")
