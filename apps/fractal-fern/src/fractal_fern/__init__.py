"""fractal-fern: Barnsley fern via the chaos game.

Four affine maps with carefully chosen weights produce the fern attractor.
From Barnsley's "Fractals Everywhere" (1988).

Usage:
    python -m fractal_fern [--width 800] [--height 1200] [--points 500000] [--out fern.png]
"""

from __future__ import annotations

from fractal_fern._config import DEFAULT_POINTS, DEFAULT_SIZE, OUT_PATH
from fractal_fern._kernel import FERN, chaos_game, rasterize

__all__ = ["chaos_game", "rasterize", "FERN", "DEFAULT_SIZE", "DEFAULT_POINTS", "OUT_PATH"]
