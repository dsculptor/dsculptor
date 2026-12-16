"""fractal-julia: Julia set renderer.

Contract (pure fractal):
    init    = BBox(-1.6, 1.6, -1.2, 1.2) + ImageSize + seed c
    process = escape-time iteration of z ← z² + c, z₀ = pixel
    emit    = smooth-coloring (hue_shift=180°) → PNG

Usage:
    python -m fractal_julia [--c -0.7+0.27015j] [--width 1600] [--help]
"""

from __future__ import annotations

from fractal_julia._config import (
    DEFAULT_BBOX,
    DEFAULT_SEED,
    DEFAULT_SIZE,
    MAX_ITER,
    OUT_PATH,
)
from fractal_julia._kernel import render
from fractal_julia._palette import colorize

__all__ = [
    "render",
    "colorize",
    "DEFAULT_BBOX",
    "DEFAULT_SIZE",
    "DEFAULT_SEED",
    "MAX_ITER",
    "OUT_PATH",
]
