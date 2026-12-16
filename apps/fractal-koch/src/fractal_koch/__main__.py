"""CLI entry point for fractal-koch."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from fractal_core import save_png

from fractal_koch import DEFAULT_DEPTH, DEFAULT_SIZE, render


def run() -> None:
    parser = argparse.ArgumentParser(description="Koch snowflake via L-system")
    parser.add_argument("--depth", type=int, default=DEFAULT_DEPTH)
    parser.add_argument("--width", type=int, default=DEFAULT_SIZE.width)
    parser.add_argument("--height", type=int, default=DEFAULT_SIZE.height)
    parser.add_argument("--out", type=Path, default=Path("koch.png"))
    args = parser.parse_args()

    img = render(depth=args.depth, width=args.width, height=args.height)
    path = save_png(img, args.out)
    print(f"wrote {path}", file=sys.stderr)


if __name__ == "__main__":
    run()
