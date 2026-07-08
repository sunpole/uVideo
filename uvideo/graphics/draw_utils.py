from __future__ import annotations

from PIL import ImageDraw


def clamp(value: float, min_value: float, max_value: float) -> float:
    """Clamp a numeric value to the inclusive range."""
    return max(min_value, min(value, max_value))


def draw_dashed_rectangle(
    draw: ImageDraw.ImageDraw,
    xy: tuple[int, int, int, int],
    color: tuple[int, int, int],
    width: int = 4,
    dash: int = 18,
    gap: int = 12,
) -> None:
    """Draw a dashed rectangle using Pillow line segments."""
    x1, y1, x2, y2 = xy

    x = x1
    while x < x2:
        draw.line((x, y1, min(x + dash, x2), y1), fill=color, width=width)
        draw.line((x, y2, min(x + dash, x2), y2), fill=color, width=width)
        x += dash + gap

    y = y1
    while y < y2:
        draw.line((x1, y, x1, min(y + dash, y2)), fill=color, width=width)
        draw.line((x2, y, x2, min(y + dash, y2)), fill=color, width=width)
        y += dash + gap
