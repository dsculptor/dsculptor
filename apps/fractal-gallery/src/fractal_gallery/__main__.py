"""CLI entry point for fractal-gallery."""

from __future__ import annotations

import argparse
from pathlib import Path

from fractal_gallery._gallery import render_all


def run() -> None:
    parser = argparse.ArgumentParser(description="Render all fractal mini-apps into a gallery")
    parser.add_argument("--out-dir", "-o", type=Path, default=Path("gallery"),
                        help="Output directory for renders")
    args = parser.parse_args()

    render_all(args.out_dir)


if __name__ == "__main__":
    run()
