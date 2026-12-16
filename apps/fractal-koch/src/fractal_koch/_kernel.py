"""L-system kernel: string rewriting + turtle rasterization for Koch snowflake.

Axiom: "F--F--F"   (equilateral triangle)
Rule:  F → "F+F--F+F"
Angle: 60°
"""

from __future__ import annotations

import math
from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray
from PIL import Image, ImageDraw

from fractal_koch._config import DEFAULT_DEPTH, DEFAULT_SIZE

Segment = tuple[float, float, float, float]


@dataclass(frozen=True)
class LSystem:
    """An L-system: axiom + production rules + turn angle (degrees)."""
    axiom: str
    rules: dict[str, str]
    angle: float


KOCH = LSystem(
    axiom="F--F--F",
    rules={"F": "F+F--F+F"},
    angle=60.0,
)


def expand(system: LSystem, depth: int) -> str:
    """Apply the rewriting rules `depth` times to the axiom."""
    s = system.axiom
    for _ in range(depth):
        s = "".join(system.rules.get(ch, ch) for ch in s)
    return s


def walk(s: str, angle_deg: float) -> list[Segment]:
    """Walk an expanded L-system string. Returns line segments."""
    angle = math.radians(angle_deg)
    x, y, theta = 0.0, 0.0, math.pi / 2
    stack: list[tuple[float, float, float]] = []
    segs: list[Segment] = []
    for ch in s:
        if ch in "Ff":
            nx = x + math.cos(theta)
            ny = y + math.sin(theta)
            if ch == "F":
                segs.append((x, y, nx, ny))
            x, y = nx, ny
        elif ch == "+":
            theta += angle
        elif ch == "-":
            theta -= angle
        elif ch == "[":
            stack.append((x, y, theta))
        elif ch == "]":
            x, y, theta = stack.pop()
    return segs


def _fit(
    segs: list[Segment], width: int, height: int, padding: int
) -> tuple[float, float, float]:
    arr = np.array(segs)
    x0 = float(arr[:, [0, 2]].min())
    x1 = float(arr[:, [0, 2]].max())
    y0 = float(arr[:, [1, 3]].min())
    y1 = float(arr[:, [1, 3]].max())
    sx = (width - 2 * padding) / max(x1 - x0, 1e-9)
    sy = (height - 2 * padding) / max(y1 - y0, 1e-9)
    return x0, y0, min(sx, sy)


def render(
    system: LSystem = KOCH,
    depth: int = DEFAULT_DEPTH,
    *,
    width: int = DEFAULT_SIZE.width,
    height: int = DEFAULT_SIZE.height,
    padding: int = 32,
    fg: tuple[int, int, int] = (220, 230, 255),
    bg: tuple[int, int, int] = (8, 10, 16),
) -> NDArray[np.uint8]:
    """Expand, walk, and rasterize an L-system to an RGB array."""
    segs = walk(expand(system, depth), system.angle)
    if not segs:
        return np.zeros((height, width, 3), dtype=np.uint8)
    x0, y0, s = _fit(segs, width, height, padding)
    img = Image.new("RGB", (width, height), bg)
    draw = ImageDraw.Draw(img)
    for a, b, c, d in segs:
        draw.line(
            (
                padding + (a - x0) * s,
                height - padding - (b - y0) * s,
                padding + (c - x0) * s,
                height - padding - (d - y0) * s,
            ),
            fill=fg,
            width=1,
        )
    return np.array(img)



