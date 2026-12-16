"""Configuration defaults for the Barnsley fern renderer."""

from pathlib import Path

from fractal_core import ImageSize

DEFAULT_SIZE = ImageSize(800, 1200)
DEFAULT_POINTS = 500_000
OUT_PATH = Path("gallery/fern.png")
