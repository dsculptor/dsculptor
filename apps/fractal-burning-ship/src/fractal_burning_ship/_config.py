"""Configuration defaults for the Burning Ship renderer."""

from pathlib import Path

from fractal_core import BBox, ImageSize

DEFAULT_BBOX = BBox(-2.0, 1.5, -2.0, 1.0)
DEFAULT_SIZE = ImageSize(1600, 1200)
MAX_ITER = 256
OUT_PATH = Path("gallery/burning_ship.png")
