"""Configuration defaults for the Mandelbrot set renderer."""

from __future__ import annotations

from pathlib import Path

from fractal_core import BBox, ImageSize

DEFAULT_BBOX = BBox(-2.2, 1.0, -1.3, 1.3)
DEFAULT_SIZE = ImageSize(1600, 1200)
MAX_ITER = 256
OUT_PATH = Path("gallery/mandelbrot.png")
