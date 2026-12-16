"""CLI entry point for fractal-newton."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from fractal_core import ImageSize, save_png

from fractal_newton import DEFAULT_SIZE, MAX_ITER, colorize, render


def run() -> None:
    parser = argparse.ArgumentParser(description="Newton fractal renderer (z³ − 1)")
    parser.add_argument("--width", type=int, default=DEFAULT_SIZE.width)
    parser.add_argument("--height", type=int, default=DEFAULT_SIZE.height)
    parser.add_argument("--iters", type=int, default=MAX_ITER)
    parser.add_argument("--out", type=Path, default=Path("newton.png"))
    args = parser.parse_args()

    size = ImageSize(args.width, args.height)
    root_id, it = render(size=size, max_iter=args.iters)
    img = colorize(root_id, it, max_iter=args.iters)
    path = save_png(img, args.out)
    print(f"wrote {path}", file=sys.stderr)


if __name__ == "__main__":
    run()
