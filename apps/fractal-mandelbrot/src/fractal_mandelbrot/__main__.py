"""CLI entry point for fractal-mandelbrot.

Usage:
    python -m fractal_mandelbrot [--width 1600] [--height 1200] [--iters 256] [--out path.png]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from fractal_core import save_png

from fractal_mandelbrot import DEFAULT_SIZE, MAX_ITER, colorize, render


def run() -> None:
    parser = argparse.ArgumentParser(description="Mandelbrot set renderer")
    parser.add_argument("--width", type=int, default=DEFAULT_SIZE.width)
    parser.add_argument("--height", type=int, default=DEFAULT_SIZE.height)
    parser.add_argument("--iters", type=int, default=MAX_ITER)
    parser.add_argument("--out", type=Path, default=Path("mandelbrot.png"))
    args = parser.parse_args()

    from fractal_core import ImageSize
    size = ImageSize(args.width, args.height)

    iters = render(size=size, max_iter=args.iters)
    img = colorize(iters, max_iter=args.iters)
    path = save_png(img, args.out)
    print(f"wrote {path}", file=sys.stderr)


def run_cli() -> None:
    """Typer/click-compatible alias."""
    run()


if __name__ == "__main__":
    run()
