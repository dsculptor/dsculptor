"""Configuration defaults for the Koch snowflake renderer."""

from pathlib import Path

from fractal_core import ImageSize

DEFAULT_SIZE = ImageSize(1600, 1600)
DEFAULT_DEPTH = 5
OUT_PATH = Path("gallery/koch.png")
