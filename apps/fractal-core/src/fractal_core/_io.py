"""PNG I/O."""

from __future__ import annotations

from pathlib import Path

import numpy as np
from numpy.typing import NDArray
from PIL import Image


def save_png(pixels: NDArray[np.uint8], path: Path) -> Path:
    """Write an (H, W, 3) uint8 array as a PNG. Creates parent directories."""
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(pixels, mode="RGB").save(path)
    return path


def save_rgb(pixels: NDArray[np.uint8], path: Path) -> Path:
    """Alias for save_png — backward-compatible name."""
    return save_png(pixels, path)
