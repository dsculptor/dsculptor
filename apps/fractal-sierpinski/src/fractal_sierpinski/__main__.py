"""CLI entry point for fractal-sierpinski."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from fractal_core import save_png

from fractal_sierpinski import DEFAULT_POINTS, DEFAULT_SIZE, SIERPINSKI, chaos_game, rasterize


def run() -> None:
    parser = argparse.ArgumentParser(description="Sierpinski triangle via chaos game")
    parser.add_argument("--width", type=int, default=DEFAULT_SIZE.width)
    parser.add_argument("--height", type=int, default=DEFAULT_SIZE.height)
    parser.add_argument("--points", type=int, default=DEFAULT_POINTS)
    parser.add_argument("--out", type=Path, default=Path("sierpinski.png"))
    args = parser.parse_args()

    pts = chaos_game(SIERPINSKI, args.points)
    img = rasterize(pts, args.width, args.height, color=(180, 200, 255))
    path = save_png(img, args.out)
    print(f"wrote {path}", file=sys.stderr)


if __name__ == "__main__":
    run()
