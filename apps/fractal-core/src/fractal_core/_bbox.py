"""Bounding box — the shared viewport in complex space."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class BBox:
    """Axis-aligned viewing window in the complex plane."""

    x_min: float
    x_max: float
    y_min: float
    y_max: float

    @property
    def aspect(self) -> float:
        """width / height ratio."""
        return (self.x_max - self.x_min) / max(self.y_max - self.y_min, 1e-9)

    @property
    def width(self) -> float:
        return self.x_max - self.x_min

    @property
    def height(self) -> float:
        return self.y_max - self.y_min

    def scale(self, factor: float) -> BBox:
        """Return a new BBox centered at the same point but scaled by *factor*."""
        cx = (self.x_min + self.x_max) / 2
        cy = (self.y_min + self.y_max) / 2
        hw = self.width * factor / 2
        hh = self.height * factor / 2
        return BBox(cx - hw, cx + hw, cy - hh, cy + hh)

    def __repr__(self) -> str:
        x_part = f"x=[{self.x_min:.4f}, {self.x_max:.4f}]"
        y_part = f"y=[{self.y_min:.4f}, {self.y_max:.4f}]"
        return f"BBox({x_part}, {y_part})"
