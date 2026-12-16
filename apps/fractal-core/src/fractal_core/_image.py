"""Image dimensions."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ImageSize:
    """Width and height in pixels."""

    width: int
    height: int

    @property
    def shape(self) -> tuple[int, int]:
        """(height, width) for numpy array construction."""
        return (self.height, self.width)

    @property
    def pixels(self) -> int:
        """Total pixel count."""
        return self.width * self.height
