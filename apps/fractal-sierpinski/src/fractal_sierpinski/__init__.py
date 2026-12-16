"""fractal-sierpinski: Sierpinski triangle via the chaos game.

Pure fractal: 3 half-scale affine maps produce the attractor.
Dimension: log 3 / log 2 ≈ 1.585

Usage:
    python -m fractal_sierpinski [--width 1024] [--height 1024]
    python -m fractal_sierpinski [--points 300000] [--out sierpinski.png]
"""

from __future__ import annotations

from fractal_sierpinski._config import DEFAULT_POINTS, DEFAULT_SIZE, OUT_PATH
from fractal_sierpinski._kernel import SIERPINSKI, chaos_game, rasterize

__all__ = ["chaos_game", "rasterize", "SIERPINSKI", "DEFAULT_SIZE", "DEFAULT_POINTS", "OUT_PATH"]
