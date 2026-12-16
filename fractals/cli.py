"""Typer CLI: `uv run fractals <subcommand> [...]`.

Each subcommand delegates to the corresponding fractal mini-app.
"""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import numpy as np
import typer
from fractal_core import BBox as CoreBBox
from fractal_core import ImageSize
from numpy.typing import NDArray

from . import canvas, escape
from .ifs import FERN, SIERPINSKI, chaos_game, rasterize
from .lsystem import KOCH, TREE, render_lsystem

app = typer.Typer(
    add_completion=False,
    help="Render the classic fractals — escape-time, Newton, IFS, L-systems.",
    no_args_is_help=True,
)

# ------------------------------------------------------------------------------
# shared option types
# ------------------------------------------------------------------------------

WidthOpt = Annotated[int, typer.Option("--width", "-w", help="Image width in px.")]
HeightOpt = Annotated[int, typer.Option("--height", "-H", help="Image height in px.")]
IterOpt = Annotated[int, typer.Option("--iters", "-i", help="Max iterations.")]
OutOpt = Annotated[Path, typer.Option("--out", "-o", help="Output PNG path.")]
PointsOpt = Annotated[
    int, typer.Option("--points", "-n", help="Chaos game point count.")
]
DepthOpt = Annotated[int, typer.Option("--depth", "-d", help="L-system rewrite depth.")]


def _core_bbox(bbox: escape.BBox) -> CoreBBox:
    return CoreBBox(bbox.x_min, bbox.x_max, bbox.y_min, bbox.y_max)


def _save(pixels: NDArray[np.uint8], out: Path) -> None:
    saved = canvas.save_rgb(pixels, out)
    typer.echo(f"wrote {saved}")


# ------------------------------------------------------------------------------
# escape-time family
# ------------------------------------------------------------------------------


@app.command()
def mandelbrot(
    width: WidthOpt = 1600,
    height: HeightOpt = 1200,
    iters: IterOpt = 256,
    out: OutOpt = Path("gallery/mandelbrot.png"),
) -> None:
    """The Mandelbrot set."""
    from fractal_mandelbrot import colorize as _colorize
    from fractal_mandelbrot import render as _render
    arr = _render(ImageSize(width, height), _core_bbox(escape.MANDELBROT_BBOX), iters)
    _save(_colorize(arr, iters), out)


JuliaSeedOpt = Annotated[
    str, typer.Option("--c", "-c", help="Seed, e.g. -0.7+0.27015j.")
]


@app.command()
def julia(
    c: JuliaSeedOpt = "-0.7+0.27015j",
    width: WidthOpt = 1600,
    height: HeightOpt = 1200,
    iters: IterOpt = 256,
    out: OutOpt = Path("gallery/julia.png"),
) -> None:
    """A Julia set for the given complex seed."""
    from fractal_julia import colorize as _colorize
    from fractal_julia import render as _render
    seed = complex(c)
    arr = _render(ImageSize(width, height), _core_bbox(escape.JULIA_BBOX), iters, c=seed)
    _save(_colorize(arr, iters, hue_shift=180.0), out)


@app.command(name="burning-ship")
def burning_ship(
    width: WidthOpt = 1600,
    height: HeightOpt = 1200,
    iters: IterOpt = 256,
    out: OutOpt = Path("gallery/burning_ship.png"),
) -> None:
    """The Burning Ship — Mandelbrot with absolute values."""
    from fractal_burning_ship import colorize as _colorize
    from fractal_burning_ship import render as _render
    arr = _render(ImageSize(width, height), _core_bbox(escape.BURNING_BBOX), iters)
    _save(_colorize(arr, iters, hue_shift=30.0), out)


# ------------------------------------------------------------------------------
# newton family
# ------------------------------------------------------------------------------


@app.command()
def newton(
    width: WidthOpt = 1200,
    height: HeightOpt = 1200,
    iters: IterOpt = 60,
    out: OutOpt = Path("gallery/newton.png"),
) -> None:
    """Newton fractal for z³ − 1."""
    from fractal_newton import colorize as _colorize
    from fractal_newton import render as _render
    root_id, it = _render(ImageSize(width, height), max_iter=iters)
    _save(_colorize(root_id, it, max_iter=iters), out)


# ------------------------------------------------------------------------------
# ifs family (chaos game)
# ------------------------------------------------------------------------------


@app.command()
def sierpinski(
    width: WidthOpt = 1024,
    height: HeightOpt = 1024,
    points: PointsOpt = 300_000,
    out: OutOpt = Path("gallery/sierpinski.png"),
) -> None:
    """Sierpinski triangle via the chaos game."""
    pts = chaos_game(SIERPINSKI, points)
    _save(rasterize(pts, width, height, color=(180, 200, 255)), out)


@app.command()
def fern(
    width: WidthOpt = 800,
    height: HeightOpt = 1200,
    points: PointsOpt = 500_000,
    out: OutOpt = Path("gallery/fern.png"),
) -> None:
    """Barnsley fern via the chaos game."""
    pts = chaos_game(FERN, points)
    _save(rasterize(pts, width, height, color=(120, 220, 90)), out)


# ------------------------------------------------------------------------------
# l-system family
# ------------------------------------------------------------------------------


@app.command()
def koch(
    depth: DepthOpt = 5,
    width: WidthOpt = 1600,
    height: HeightOpt = 1600,
    out: OutOpt = Path("gallery/koch.png"),
) -> None:
    """Koch snowflake via L-system."""
    img = render_lsystem(KOCH, depth, width=width, height=height)
    _save(img, out)


@app.command()
def tree(
    depth: DepthOpt = 5,
    width: WidthOpt = 1200,
    height: HeightOpt = 1600,
    out: OutOpt = Path("gallery/tree.png"),
) -> None:
    """Recursive fractal tree via L-system."""
    img = render_lsystem(TREE, depth, width=width, height=height)
    _save(img, out)


# ------------------------------------------------------------------------------
# render-everything
# ------------------------------------------------------------------------------


def _render_gallery(out_dir: Path) -> None:
    """Delegate to fractal-gallery mini-app."""
    from fractal_gallery._gallery import render_all
    render_all(out_dir)


@app.command(name="all")
def render_all(
    out_dir: Annotated[
        Path, typer.Option("--out-dir", "-o", help="Gallery directory.")
    ] = Path("gallery"),
) -> None:
    """Render every fractal at default settings into a gallery directory."""
    _render_gallery(out_dir)


def build_all() -> None:
    """`uv run build-all` — render the canonical gallery into ./gallery/."""
    _render_gallery(Path("gallery"))
