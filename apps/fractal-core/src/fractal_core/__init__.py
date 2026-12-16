"""fractal-core: shared primitives for all fractal renderers.

Every fractal mini-app imports from this package:
    BBox, ImageSize, make_grid,
    hsv_to_rgb, save_png

Contract: init → process → emit
    init   = BBox + ImageSize
    process = make_grid + kernel
    emit   = hsv_to_rgb + save_png
"""

from fractal_core._bbox import BBox
from fractal_core._color import hsv_to_rgb
from fractal_core._grid import make_grid
from fractal_core._image import ImageSize
from fractal_core._io import save_png

__all__ = [
    "BBox",
    "ImageSize",
    "make_grid",
    "hsv_to_rgb",
    "save_png",
]
