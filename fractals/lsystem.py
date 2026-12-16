"""L-system fractals — delegates to fractal-koch and fractal-tree mini-apps."""

from __future__ import annotations

from typing import Any

import numpy as np
from fractal_koch._kernel import KOCH
from fractal_koch._kernel import render as _koch_render
from fractal_tree._kernel import TREE
from fractal_tree._kernel import render as _tree_render
from numpy.typing import NDArray


def render_lsystem(
    system: Any,
    depth: int,
    *,
    width: int,
    height: int,
) -> NDArray[np.uint8]:
    """Render an L-system through the legacy `fractals.lsystem` API."""
    if system is TREE:
        return _tree_render(system, depth, width=width, height=height)
    return _koch_render(system, depth, width=width, height=height)


__all__ = ["KOCH", "TREE", "render_lsystem"]
