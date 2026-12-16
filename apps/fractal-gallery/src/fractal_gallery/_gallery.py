"""The gallery renderer — calls every fractal mini-app and saves to disk."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path
from time import perf_counter

from fractal_burning_ship import MAX_ITER as BS_ITER
from fractal_burning_ship import colorize as colorize_burn
from fractal_burning_ship import render as render_burn
from fractal_core import save_png
from fractal_fern import DEFAULT_POINTS as F_PTS
from fractal_fern import DEFAULT_SIZE as F_SIZE
from fractal_fern import FERN
from fractal_fern import chaos_game as fern_chaos_game
from fractal_julia import DEFAULT_SEED
from fractal_julia import MAX_ITER as J_ITER
from fractal_julia import colorize as colorize_julia
from fractal_julia import render as render_julia
from fractal_koch import DEFAULT_DEPTH as K_DEPTH
from fractal_koch import DEFAULT_SIZE as K_SIZE
from fractal_koch import render as render_koch
from fractal_mandelbrot import MAX_ITER as MB_ITER
from fractal_mandelbrot import colorize as colorize_mandelbrot

# Import every fractal's public render + colorize
from fractal_mandelbrot import render as render_mandelbrot
from fractal_newton import MAX_ITER as N_ITER
from fractal_newton import colorize as colorize_newton
from fractal_newton import render as render_newton
from fractal_sierpinski import DEFAULT_POINTS as S_PTS
from fractal_sierpinski import DEFAULT_SIZE as S_SIZE
from fractal_sierpinski import SIERPINSKI, rasterize
from fractal_sierpinski import chaos_game as sierpinski_chaos_game
from fractal_tree import DEFAULT_DEPTH as T_DEPTH
from fractal_tree import DEFAULT_SIZE as T_SIZE
from fractal_tree import render as render_tree


def _render_one(name: str, fn: Callable[..., None], *args: object, **kwargs: object) -> float:
    """Render one fractal, timing it. Returns elapsed seconds."""
    print(f"  {name} ...", end=" ", flush=True)
    t0 = perf_counter()
    fn(*args, **kwargs)
    elapsed = perf_counter() - t0
    print(f"{elapsed:.2f}s")
    return elapsed


def render_all(out_dir: Path) -> None:
    """Render every fractal at default settings into a directory."""
    out_dir.mkdir(parents=True, exist_ok=True)
    total = 0.0

    total += _render_one("Mandelbrot", _mandelbrot, out_dir)
    total += _render_one("Julia", _julia, out_dir)
    total += _render_one("Burning Ship", _burning_ship, out_dir)
    total += _render_one("Newton", _newton, out_dir)
    total += _render_one("Sierpinski", _sierpinski, out_dir)
    total += _render_one("Fern", _fern, out_dir)
    total += _render_one("Koch", _koch, out_dir)
    total += _render_one("Tree", _tree, out_dir)

    print(f"\n✨ Gallery complete — {total:.2f}s total → {out_dir}/")


def _mandelbrot(out_dir: Path) -> None:
    iters = render_mandelbrot()
    img = colorize_mandelbrot(iters, MB_ITER)
    save_png(img, out_dir / "mandelbrot.png")


def _julia(out_dir: Path) -> None:
    iters = render_julia(c=DEFAULT_SEED)
    img = colorize_julia(iters, J_ITER)
    save_png(img, out_dir / "julia.png")


def _burning_ship(out_dir: Path) -> None:
    iters = render_burn()
    img = colorize_burn(iters, BS_ITER)
    save_png(img, out_dir / "burning_ship.png")


def _newton(out_dir: Path) -> None:
    root_id, it = render_newton()
    img = colorize_newton(root_id, it, N_ITER)
    save_png(img, out_dir / "newton.png")


def _sierpinski(out_dir: Path) -> None:
    pts = sierpinski_chaos_game(SIERPINSKI, S_PTS)
    img = rasterize(pts, S_SIZE.width, S_SIZE.height, color=(180, 200, 255))
    save_png(img, out_dir / "sierpinski.png")


def _fern(out_dir: Path) -> None:
    pts = fern_chaos_game(FERN, F_PTS)
    img = rasterize(pts, F_SIZE.width, F_SIZE.height, color=(120, 220, 90))
    save_png(img, out_dir / "fern.png")


def _koch(out_dir: Path) -> None:
    img = render_koch(depth=K_DEPTH, width=K_SIZE.width, height=K_SIZE.height)
    save_png(img, out_dir / "koch.png")


def _tree(out_dir: Path) -> None:
    img = render_tree(depth=T_DEPTH, width=T_SIZE.width, height=T_SIZE.height)
    save_png(img, out_dir / "tree.png")
