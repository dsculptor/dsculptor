"""Configuration defaults for the tree renderer."""

from pathlib import Path

from fractal_core import ImageSize

DEFAULT_SIZE = ImageSize(1200, 1600)
DEFAULT_DEPTH = 5
OUT_PATH = Path("gallery/tree.png")
