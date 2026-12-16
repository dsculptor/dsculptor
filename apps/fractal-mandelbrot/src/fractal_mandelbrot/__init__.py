"""fractal-mandelbrot: the Mandelbrot set renderer.

Contract (pure fractal):
    init    = BBox(-2.2, 1.0, -1.3, 1.3) + ImageSize
    process = escape-time iteration of z ← z² + c
    emit    = smooth-coloring → PNG

Usage:
    python -m fractal_mandelbrot [--width 1600] [--height 1200] [--out mandelbrot.png]
"""

from __future__ import annotations

from fractal_mandelbrot._config import (
    DEFAULT_BBOX,
    DEFAULT_SIZE,
    MAX_ITER,
    OUT_PATH,
)
from fractal_mandelbrot._kernel import render
from fractal_mandelbrot._palette import colorize

__all__ = [
    "render",
    "colorize",
    "DEFAULT_BBOX",
    "DEFAULT_SIZE",
    "MAX_ITER",
    "OUT_PATH",
]
