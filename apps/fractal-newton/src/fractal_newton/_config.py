"""Configuration defaults for the Newton fractal renderer."""

from pathlib import Path

from fractal_core import BBox, ImageSize

DEFAULT_BBOX = BBox(-1.5, 1.5, -1.5, 1.5)
DEFAULT_SIZE = ImageSize(1200, 1200)
MAX_ITER = 60
OUT_PATH = Path("gallery/newton.png")
