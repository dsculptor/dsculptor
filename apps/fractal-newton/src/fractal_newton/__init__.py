"""fractal-newton: Newton fractal for z³ − 1 = 0.

Each pixel is colored by which root the iteration converges to, with
brightness modulated by convergence speed. Three basins, each with a
fractal boundary — proof that even a 'simple' polynomial hides chaos.

Usage:
    python -m fractal_newton [--width 1200] [--height 1200] [--out newton.png]
"""

from __future__ import annotations

from fractal_newton._config import DEFAULT_BBOX, DEFAULT_SIZE, MAX_ITER, OUT_PATH
from fractal_newton._kernel import colorize, render

__all__ = ["render", "colorize", "DEFAULT_BBOX", "DEFAULT_SIZE", "MAX_ITER", "OUT_PATH"]
