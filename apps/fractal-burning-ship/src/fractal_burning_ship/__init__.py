"""fractal-burning-ship: the Burning Ship fractal.

The iteration uses absolute values — the map is no longer analytic,
producing hard angles, antennas, and silhouettes that look like ships ablaze.

Usage:
    python -m fractal_burning_ship [--width 1600] [--height 1200] [--out burning_ship.png]
"""

from __future__ import annotations

from fractal_burning_ship._config import DEFAULT_BBOX, DEFAULT_SIZE, MAX_ITER, OUT_PATH
from fractal_burning_ship._kernel import render
from fractal_burning_ship._palette import colorize

__all__ = ["render", "colorize", "DEFAULT_BBOX", "DEFAULT_SIZE", "MAX_ITER", "OUT_PATH"]
