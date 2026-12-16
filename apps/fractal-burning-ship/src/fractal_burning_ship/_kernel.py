"""Escape-time kernel for the Burning Ship.

    z ← (|Re z| + i·|Im z|)² + c,  z₀ = 0

The absolute values break analyticity, creating the signature "ship on fire" look.
"""

from __future__ import annotations

import numpy as np
from fractal_core import BBox, ImageSize, make_grid
from numpy.typing import NDArray

from fractal_burning_ship._config import DEFAULT_BBOX, DEFAULT_SIZE, MAX_ITER

Complex = NDArray[np.complexfloating]


def render(
    size: ImageSize = DEFAULT_SIZE,
    bbox: BBox = DEFAULT_BBOX,
    max_iter: int = MAX_ITER,
) -> NDArray[np.floating]:
    grid = make_grid(size, bbox)
    z = np.zeros_like(grid)
    c: Complex = grid
    iters = np.full(grid.shape, float(max_iter), dtype=np.float32)
    active = np.ones(grid.shape, dtype=bool)
    for i in range(max_iter):
        z[active] = (np.abs(z[active].real) + 1j * np.abs(z[active].imag)) ** 2 + c[active]
        escaped = active & (np.abs(z) > 2.0)
        if escaped.any():
            zr = np.abs(z[escaped])
            smooth = i + 1 - np.log(np.log(zr)) / np.log(2.0)
            iters[escaped] = np.minimum(smooth, float(max_iter))
        active &= ~escaped
        if not active.any():
            break
    return iters

