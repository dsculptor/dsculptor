"""IFS fractals — delegates to fractal-sierpinski and fractal-fern mini-apps."""

from __future__ import annotations

from typing import Any

import numpy as np
from fractal_fern._kernel import FERN
from fractal_fern._kernel import chaos_game as _fern_chaos
from fractal_sierpinski._kernel import SIERPINSKI
from fractal_sierpinski._kernel import chaos_game as _sier_chaos
from fractal_sierpinski._kernel import rasterize as _rasterize
from numpy.typing import NDArray


def chaos_game(system: Any, n_points: int, *, seed: int = 0) -> NDArray[np.float64]:
    """Run the matching mini-app chaos game through the legacy API."""
    if system is FERN:
        return _fern_chaos(system, n_points, seed=seed)
    return _sier_chaos(system, n_points, seed=seed)


def rasterize(
    pts: NDArray[np.float64],
    width: int,
    height: int,
    *,
    padding: float = 0.05,
    color: tuple[int, int, int] = (180, 200, 255),
) -> NDArray[np.uint8]:
    """Rasterize an IFS point cloud through the legacy API."""
    return _rasterize(pts, width, height, padding=padding, color=color)


__all__ = ["FERN", "SIERPINSKI", "chaos_game", "rasterize"]
