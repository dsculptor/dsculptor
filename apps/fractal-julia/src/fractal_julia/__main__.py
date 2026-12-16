"""CLI entry point for fractal-julia.

Usage:
    python -m fractal_julia [--c -0.7+0.27015j] [--width 1600] [--out julia.png]
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from fractal_core import ImageSize, save_png

from fractal_julia import DEFAULT_SEED, DEFAULT_SIZE, MAX_ITER, colorize, render


def parse_complex(s: str) -> complex:
    """Parse a complex number from string like '-0.7+0.27015j'."""
    try:
        return complex(s.replace(" ", ""))
    except ValueError as err:
        raise argparse.ArgumentTypeError(f"invalid complex number: {s}") from err


def run() -> None:
    parser = argparse.ArgumentParser(description="Julia set renderer")
    parser.add_argument(
        "--c",
        type=parse_complex,
        default=str(DEFAULT_SEED),
        help="Seed value, e.g. -0.7+0.27015j",
    )
    parser.add_argument("--width", type=int, default=DEFAULT_SIZE.width)
    parser.add_argument("--height", type=int, default=DEFAULT_SIZE.height)
    parser.add_argument("--iters", type=int, default=MAX_ITER)
    parser.add_argument("--out", type=Path, default=Path("julia.png"))
    args = parser.parse_args()

    size = ImageSize(args.width, args.height)
    iters = render(size=size, max_iter=args.iters, c=args.c)
    img = colorize(iters, max_iter=args.iters)
    path = save_png(img, args.out)
    print(f"wrote {path}", file=sys.stderr)


if __name__ == "__main__":
    run()
