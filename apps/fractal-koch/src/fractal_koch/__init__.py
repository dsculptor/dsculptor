"""fractal-koch: Koch snowflake via L-system.

The original "monster curve" — finite area, infinite non-differentiable
perimeter. Each iteration replaces every segment with four shorter ones.
Dimension: log 4 / log 3 ≈ 1.262

Usage:
    python -m fractal_koch [--depth 5] [--width 1600] [--height 1600] [--out koch.png]
"""

from __future__ import annotations

from fractal_koch._config import DEFAULT_DEPTH, DEFAULT_SIZE, OUT_PATH
from fractal_koch._kernel import render

__all__ = ["render", "DEFAULT_SIZE", "DEFAULT_DEPTH", "OUT_PATH"]
