"""Vectorized HSV → RGB conversion."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray


def hsv_to_rgb(
    h: NDArray[np.floating],
    s: NDArray[np.floating],
    v: NDArray[np.floating],
) -> NDArray[np.float32]:
    """Vectorized HSV→RGB. h in [0, 360), s, v in [0, 1]. Returns (..., 3)."""
    c = v * s
    h6 = (h / 60.0) % 6.0
    x = c * (1.0 - np.abs(h6 % 2.0 - 1.0))
    zero = np.zeros_like(c)
    sector = h6.astype(np.int32) % 6
    r = np.choose(sector, [c, x, zero, zero, x, c])
    g = np.choose(sector, [x, c, c, x, zero, zero])
    b = np.choose(sector, [zero, zero, x, c, c, x])
    m = v - c
    return np.stack([r + m, g + m, b + m], axis=-1)
