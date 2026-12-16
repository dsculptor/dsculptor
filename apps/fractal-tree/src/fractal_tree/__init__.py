"""fractal-tree: Recursive fractal tree via L-system.

An L-system with branching (brackets push/pop turtle state) grows a
natural-looking tree. Lindenmayer invented the formalism in 1968 to model
seaweed; the same trick powers foliage in every video game on Earth.

Usage:
    python -m fractal_tree [--depth 5] [--width 1200] [--height 1600] [--out tree.png]
"""

from __future__ import annotations

from fractal_tree._config import DEFAULT_DEPTH, DEFAULT_SIZE, OUT_PATH
from fractal_tree._kernel import render

__all__ = ["render", "DEFAULT_SIZE", "DEFAULT_DEPTH", "OUT_PATH"]
