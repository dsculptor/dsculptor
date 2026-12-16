"""CLI entry point for fractal-burning-ship."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from fractal_core import ImageSize, save_png

from fractal_burning_ship import DEFAULT_SIZE, MAX_ITER, colorize, render


def run() -> None:
    parser = argparse.ArgumentParser(description="Burning Ship fractal renderer")
    parser.add_argument("--width", type=int, default=DEFAULT_SIZE.width)
    parser.add_argument("--height", type=int, default=DEFAULT_SIZE.height)
    parser.add_argument("--iters", type=int, default=MAX_ITER)
    parser.add_argument("--out", type=Path, default=Path("burning_ship.png"))
    args = parser.parse_args()

    size = ImageSize(args.width, args.height)
    iters = render(size=size, max_iter=args.iters)
    img = colorize(iters, max_iter=args.iters)
    path = save_png(img, args.out)
    print(f"wrote {path}", file=sys.stderr)


if __name__ == "__main__":
    run()
