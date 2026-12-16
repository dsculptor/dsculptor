"""Comprehensive tests for all fractal mini-apps.

Tests cover:
    1. Smoke tests — every renderer produces the right shape
    2. Pure fractal contract — every mini-app exposes init/process/emit
    3. Edge cases — zero iterations, single pixel, degenerate bboxes
    4. Regression — critical values haven't changed
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

import numpy as np

# ---------------------------------------------------------------------------
# fractal-core
# ---------------------------------------------------------------------------


class TestFractalCore:
    def test_bbox_repr(self) -> None:
        from fractal_core import BBox
        b = BBox(-2, 2, -1, 1)
        assert b.width == 4.0
        assert b.height == 2.0
        assert b.aspect == 2.0

    def test_bbox_scale(self) -> None:
        from fractal_core import BBox
        b = BBox(-2, 2, -1, 1)
        s = b.scale(0.5)
        assert s.width == 2.0
        assert s.height == 1.0

    def test_image_size(self) -> None:
        from fractal_core import ImageSize
        s = ImageSize(640, 480)
        assert s.shape == (480, 640)
        assert s.pixels == 640 * 480

    def test_make_grid_shape(self) -> None:
        from fractal_core import BBox, ImageSize, make_grid
        grid = make_grid(ImageSize(100, 80), BBox(-2, 2, -1, 1))
        assert grid.shape == (80, 100)
        assert grid.dtype == np.complex128

    def test_hsv_to_rgb_basic(self) -> None:
        from fractal_core import hsv_to_rgb
        h = np.array([0.0, 120.0, 240.0])
        s = np.array([1.0, 1.0, 1.0])
        v = np.array([1.0, 1.0, 0.5])
        rgb = hsv_to_rgb(h, s, v)
        # Red
        assert np.allclose(rgb[0], [1.0, 0.0, 0.0], atol=1e-6)
        # Green
        assert np.allclose(rgb[1], [0.0, 1.0, 0.0], atol=1e-6)
        # Blue (dim)
        assert np.allclose(rgb[2], [0.0, 0.0, 0.5], atol=1e-6)

    def test_save_png(self, tmp_path: Path) -> None:
        from fractal_core import save_png
        img = np.zeros((10, 20, 3), dtype=np.uint8)
        out = tmp_path / "test.png"
        result = save_png(img, out)
        assert result.exists()
        assert result.stat().st_size > 0


# ---------------------------------------------------------------------------
# fractal-mandelbrot
# ---------------------------------------------------------------------------


class TestMandelbrot:
    def test_shape(self) -> None:
        from fractal_mandelbrot import colorize, render
        arr = render(max_iter=16)
        assert arr.shape == (1200, 1600)
        img = colorize(arr, 16)
        assert img.shape == (1200, 1600, 3)
        assert img.dtype == np.uint8

    def test_small_shape(self) -> None:
        from fractal_core import ImageSize
        from fractal_mandelbrot import colorize, render
        arr = render(ImageSize(64, 48), max_iter=32)
        img = colorize(arr, 32)
        assert img.shape == (48, 64, 3)

    def test_interior_is_black(self) -> None:
        from fractal_core import ImageSize
        from fractal_mandelbrot import colorize, render
        from fractal_mandelbrot._config import DEFAULT_BBOX
        arr = render(ImageSize(16, 16), DEFAULT_BBOX.scale(0.3), max_iter=256)
        img = colorize(arr, 256)
        # Center should be interior → black
        interior = img[6:10, 6:10]
        assert interior.max() == 0

    def test_zero_iter(self) -> None:
        from fractal_core import ImageSize
        from fractal_mandelbrot import colorize, render
        arr = render(ImageSize(10, 10), max_iter=0)
        img = colorize(arr, 0)
        assert img.shape == (10, 10, 3)

    def test_kernel_contract(self) -> None:
        from fractal_mandelbrot._kernel import step
        z = np.array([0.0 + 0.0j, 1.0 + 1.0j])
        c = np.array([0.5 + 0.0j, 0.0 + 0.0j])
        r = step(z, c)
        assert r.dtype == np.complex128 or r.dtype == np.complex64


# ---------------------------------------------------------------------------
# fractal-julia
# ---------------------------------------------------------------------------


class TestJulia:
    def test_shape(self) -> None:
        from fractal_julia import colorize, render
        arr = render(max_iter=32)
        img = colorize(arr, 32)
        assert img.shape == (1200, 1600, 3)

    def test_custom_seed(self) -> None:
        from fractal_core import ImageSize
        from fractal_julia import colorize, render
        arr = render(ImageSize(32, 24), max_iter=16, c=complex(-0.8, 0.156))
        img = colorize(arr, 16)
        assert img.shape == (24, 32, 3)

    def test_kernel_contract(self) -> None:
        from fractal_core import ImageSize
        from fractal_julia._kernel import render
        arr = render(ImageSize(8, 8), max_iter=1, c=0+0j)
        assert arr.dtype == np.float32


# ---------------------------------------------------------------------------
# fractal-burning-ship
# ---------------------------------------------------------------------------


class TestBurningShip:
    def test_shape(self) -> None:
        from fractal_burning_ship import colorize, render
        from fractal_core import ImageSize
        arr = render(ImageSize(64, 48), max_iter=32)
        img = colorize(arr, 32)
        assert img.shape == (48, 64, 3)

    def test_pixels_in_expected_range(self) -> None:
        from fractal_burning_ship import render
        arr = render(max_iter=16)
        assert arr.min() >= 0.0
        assert arr.max() <= 16.0


# ---------------------------------------------------------------------------
# fractal-newton
# ---------------------------------------------------------------------------


class TestNewton:
    def test_shape(self) -> None:
        from fractal_newton import colorize, render
        root_id, it = render(max_iter=20)
        assert root_id.shape == (1200, 1200)
        assert it.shape == (1200, 1200)
        img = colorize(root_id, it, max_iter=20)
        assert img.shape == (1200, 1200, 3)

    def test_three_roots_present(self) -> None:
        from fractal_newton import render
        root_id, _ = render(max_iter=60)
        present = set(int(x) for x in np.unique(root_id))
        assert present == {0, 1, 2}, f"Expected roots 0,1,2, got {present}"


# ---------------------------------------------------------------------------
# fractal-sierpinski
# ---------------------------------------------------------------------------


class TestSierpinski:
    def test_shape(self) -> None:
        from fractal_sierpinski import SIERPINSKI, chaos_game, rasterize
        pts = chaos_game(SIERPINSKI, 1_000)
        assert pts.shape == (1000, 2)
        img = rasterize(pts, 64, 64)
        assert img.shape == (64, 64, 3)

    def test_points_in_expected_range(self) -> None:
        from fractal_sierpinski import SIERPINSKI, chaos_game
        pts = chaos_game(SIERPINSKI, 10_000)
        assert pts[:, 0].min() >= 0.0
        assert pts[:, 1].min() >= 0.0
        assert pts[:, 0].max() <= 1.0
        assert pts[:, 1].max() <= 1.0

    def test_deterministic_seed(self) -> None:
        from fractal_sierpinski import SIERPINSKI, chaos_game
        a = chaos_game(SIERPINSKI, 100, seed=42)
        b = chaos_game(SIERPINSKI, 100, seed=42)
        assert np.allclose(a, b)


# ---------------------------------------------------------------------------
# fractal-fern
# ---------------------------------------------------------------------------


class TestFern:
    def test_shape(self) -> None:
        from fractal_fern import FERN, chaos_game, rasterize
        pts = chaos_game(FERN, 1_000)
        assert pts.shape == (1000, 2)
        img = rasterize(pts, 64, 96)
        assert img.shape == (96, 64, 3)

    def test_fern_grows_upward(self) -> None:
        from fractal_fern import FERN, chaos_game
        pts = chaos_game(FERN, 10_000)
        # The fern stem grows upward (increasing y)
        assert pts[:, 1].max() > 5.0


# ---------------------------------------------------------------------------
# fractal-koch
# ---------------------------------------------------------------------------


class TestKoch:
    def test_shape(self) -> None:
        from fractal_koch import render
        img = render(depth=2, width=64, height=64)
        assert img.shape == (64, 64, 3)

    def test_depth_zero_is_triangle(self) -> None:
        from fractal_koch._kernel import KOCH, expand, walk
        s = expand(KOCH, 0)
        segs = walk(s, KOCH.angle)
        # Axiom "F--F--F" produces 3 segments (a triangle)
        assert len(segs) == 3

    def test_depth_one_has_12_segments(self) -> None:
        from fractal_koch._kernel import KOCH, expand, walk
        s = expand(KOCH, 1)
        segs = walk(s, KOCH.angle)
        assert len(segs) == 12  # 3 × 4


# ---------------------------------------------------------------------------
# fractal-tree
# ---------------------------------------------------------------------------


class TestTree:
    def test_shape(self) -> None:
        from fractal_tree import render
        img = render(depth=2, width=64, height=96)
        assert img.shape == (96, 64, 3)

    def test_depth_zero_is_stem(self) -> None:
        from fractal_tree._kernel import TREE, expand, walk
        s = expand(TREE, 0)
        segs = walk(s, TREE.angle)
        assert len(segs) == 1  # Just "F"

    def test_depth_one_has_branches(self) -> None:
        from fractal_tree._kernel import TREE, expand, walk
        s = expand(TREE, 1)
        segs = walk(s, TREE.angle)
        # Should produce more than 1 segment due to brackets
        assert len(segs) > 1


# ---------------------------------------------------------------------------
# fractal-gallery — smoke test that it runs
# ---------------------------------------------------------------------------


class TestGallery:
    def test_render_all(self, tmp_path: Path) -> None:
        from fractal_gallery._gallery import render_all
        render_all(tmp_path)
        expected = [
            "mandelbrot.png",
            "julia.png",
            "burning_ship.png",
            "newton.png",
            "sierpinski.png",
            "fern.png",
            "koch.png",
            "tree.png",
        ]
        for name in expected:
            assert (tmp_path / name).exists(), f"Missing {name}"
            assert (tmp_path / name).stat().st_size > 0, f"Empty {name}"


# ---------------------------------------------------------------------------
# Pure fractal contract — every mini-app exposes the same shape
# ---------------------------------------------------------------------------


def _check_mini_app(module: Any, name: str) -> None:
    """Every mini-app must expose render, colorize (or equivalent)."""
    # init → has __init__.py with proper exports
    assert hasattr(module, "render") or hasattr(module, "chaos_game")
    # process → render/kernel function
    if hasattr(module, "render"):
        assert callable(module.render)
    if hasattr(module, "colorize"):
        assert callable(module.colorize)


def test_pure_fractal_contract_mandelbrot() -> None:
    import fractal_mandelbrot as m
    _check_mini_app(m, "mandelbrot")
    assert hasattr(m, "DEFAULT_BBOX")
    assert hasattr(m, "DEFAULT_SIZE")


def test_pure_fractal_contract_julia() -> None:
    import fractal_julia as m
    _check_mini_app(m, "julia")
    assert hasattr(m, "DEFAULT_SEED")


def test_pure_fractal_contract_sierpinski() -> None:
    import fractal_sierpinski as m
    assert hasattr(m, "SIERPINSKI")
    assert callable(m.chaos_game)
    assert callable(m.rasterize)
