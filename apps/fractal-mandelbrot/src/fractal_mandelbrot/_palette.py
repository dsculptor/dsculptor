"""Smooth escape-time coloring for the Mandelbrot set."""

from __future__ import annotations

import numpy as np
from fractal_core import hsv_to_rgb
from numpy.typing import NDArray


def colorize(
    iters: NDArray[np.floating],
    max_iter: int,
    *,
    hue_shift: float = 0.0,
) -> NDArray[np.uint8]:
    """Map smooth escape-time values to an RGB image. Interior pixels go black."""
    interior = iters >= max_iter - 0.5
    divisor = max(max_iter, 1)
    norm = np.clip(iters / divisor, 0.0, 1.0).astype(np.float32)
    hue = (np.sqrt(norm) * 360.0 + hue_shift) % 360.0
    sat = np.where(interior, 0.0, 0.85).astype(np.float32)
    val = np.where(interior, 0.0, 0.55 + 0.45 * np.sqrt(norm)).astype(np.float32)
    rgb = hsv_to_rgb(hue, sat, val)
    out: NDArray[np.uint8] = (np.clip(rgb, 0.0, 1.0) * 255.0).astype(np.uint8)
    return out
