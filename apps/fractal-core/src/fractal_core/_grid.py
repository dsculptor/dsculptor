"""Complex grid generation."""

from __future__ import annotations

import numpy as np
from numpy.typing import NDArray

from fractal_core._bbox import BBox
from fractal_core._image import ImageSize


def make_grid(size: ImageSize, bbox: BBox) -> NDArray[np.complex128]:
    """Generate a complex-valued grid of shape (height, width)."""
    x = np.linspace(bbox.x_min, bbox.x_max, size.width, dtype=np.float64)
    y = np.linspace(bbox.y_min, bbox.y_max, size.height, dtype=np.float64)
    grid: NDArray[np.complex128] = x[None, :] + 1j * y[:, None]
    return grid
