"""Escape-time kernel for Julia sets: z ← z² + c, z₀ = pixel."""

from __future__ import annotations

import numpy as np
from fractal_core import BBox, ImageSize, make_grid
from numpy.typing import NDArray

from fractal_julia._config import DEFAULT_BBOX, DEFAULT_SEED, DEFAULT_SIZE, MAX_ITER

Complex = NDArray[np.complexfloating]


def render(
    size: ImageSize = DEFAULT_SIZE,
    bbox: BBox = DEFAULT_BBOX,
    max_iter: int = MAX_ITER,
    c: complex = DEFAULT_SEED,
) -> NDArray[np.floating]:
    """Run Julia escape-time iteration. Returns smooth iteration counts (H, W).

    Unlike the Mandelbrot set, c is fixed across all pixels; z₀ is the pixel.
    """
    grid = make_grid(size, bbox)
    z = grid.copy()
    c_arr = np.full_like(grid, c)
    iters = np.full(grid.shape, float(max_iter), dtype=np.float32)
    active = np.ones(grid.shape, dtype=bool)
    for i in range(max_iter):
        z[active] = z[active] * z[active] + c_arr[active]
        escaped = active & (np.abs(z) > 2.0)
        if escaped.any():
            zr = np.abs(z[escaped])
            smooth = i + 1 - np.log(np.log(zr)) / np.log(2.0)
            iters[escaped] = np.minimum(smooth, float(max_iter))
        active &= ~escaped
        if not active.any():
            break
    return iters

