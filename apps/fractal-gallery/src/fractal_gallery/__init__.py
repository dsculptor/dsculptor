"""fractal-gallery: orchestrator that renders every fractal mini-app.

This is the fractal at scale ~∞ — the system itself.
It calls each mini-app's render function and writes output to a directory.

Usage:
    python -m fractal_gallery [--out-dir gallery/]
"""

from __future__ import annotations

from fractal_gallery._gallery import render_all

__all__ = ["render_all"]
