"""Configuration defaults for the Sierpinski triangle renderer."""

from pathlib import Path

from fractal_core import ImageSize

DEFAULT_SIZE = ImageSize(1024, 1024)
DEFAULT_POINTS = 300_000
OUT_PATH = Path("gallery/sierpinski.png")
