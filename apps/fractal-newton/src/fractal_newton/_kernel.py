"""Newton iteration kernel for z³ − 1.

Runs Newton's method z ← z - f(z)/f'(z) from every pixel.
Returns (root_id, iteration_count) for coloring.
"""

from __future__ import annotations

import numpy as np
from fractal_core import BBox, ImageSize, hsv_to_rgb, make_grid
from numpy.typing import NDArray

from fractal_newton._config import DEFAULT_BBOX, DEFAULT_SIZE, MAX_ITER

ROOTS = np.array(
    [1.0 + 0.0j, np.exp(2j * np.pi / 3), np.exp(-2j * np.pi / 3)],
    dtype=np.complex128,
)


def render(
    size: ImageSize = DEFAULT_SIZE,
    bbox: BBox = DEFAULT_BBOX,
    max_iter: int = MAX_ITER,
    tol: float = 1e-6,
) -> tuple[NDArray[np.int8], NDArray[np.float32]]:
    """Run Newton's method on z³−1 over a grid. Returns (root_id, iters)."""
    z: NDArray[np.complex128] = make_grid(size, bbox)
    root_id = np.full(z.shape, -1, dtype=np.int8)
    iters = np.zeros(z.shape, dtype=np.float32)
    for i in range(max_iter):
        z = z - (z**3 - 1.0) / (3.0 * z**2 + 1e-30)
        for k in range(3):
            close = (root_id == -1) & (np.abs(z - ROOTS[k]) < tol)
            root_id[close] = k
            iters[close] = i
        if (root_id >= 0).all():
            break
    unresolved = root_id == -1
    if unresolved.any():
        distances = np.stack([np.abs(z - root) for root in ROOTS], axis=0)
        root_id[unresolved] = np.argmin(distances[:, unresolved], axis=0).astype(np.int8)
        iters[unresolved] = max_iter
    return root_id, iters


def colorize(
    root_id: NDArray[np.int8],
    iters: NDArray[np.float32],
    max_iter: int = MAX_ITER,
) -> NDArray[np.uint8]:
    """One hue per root family; brightness fades with iteration count."""
    hues = np.array([0.0, 120.0, 240.0], dtype=np.float32)
    safe_idx = np.clip(root_id, 0, 2).astype(np.int32)
    h = np.where(root_id >= 0, hues[safe_idx], 0.0).astype(np.float32)
    s = np.where(root_id >= 0, 0.85, 0.0).astype(np.float32)
    v = np.clip(1.0 - iters / max_iter, 0.1, 1.0).astype(np.float32)
    rgb = hsv_to_rgb(h, s, v)
    out: NDArray[np.uint8] = (np.clip(rgb, 0.0, 1.0) * 255.0).astype(np.uint8)
    return out

