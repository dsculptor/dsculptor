"""Newton fractal — delegates to fractal-newton mini-app."""

from __future__ import annotations

from typing import Protocol

import numpy as np
from fractal_core import BBox as CoreBBox
from fractal_core import ImageSize
from fractal_newton._config import DEFAULT_BBOX as NEWTON_BBOX
from fractal_newton._kernel import colorize as _colorize
from fractal_newton._kernel import render as _render
from numpy.typing import NDArray


class BBoxLike(Protocol):
    """Viewport shape accepted by the legacy wrapper."""

    @property
    def x_min(self) -> float: ...

    @property
    def x_max(self) -> float: ...

    @property
    def y_min(self) -> float: ...

    @property
    def y_max(self) -> float: ...


def _core_bbox(bbox: BBoxLike) -> CoreBBox:
    return CoreBBox(bbox.x_min, bbox.x_max, bbox.y_min, bbox.y_max)


colorize_newton = _colorize


def render_newton(
    *,
    width: int,
    height: int,
    bbox: BBoxLike = NEWTON_BBOX,
    max_iter: int = 60,
    tol: float = 1e-6,
) -> tuple[NDArray[np.int8], NDArray[np.float32]]:
    """Render Newton fractal through the legacy `fractals.newton` API."""
    return _render(ImageSize(width, height), _core_bbox(bbox), max_iter, tol)
