from __future__ import annotations

from PIL import Image, ImageFont

from uvideo import config
from uvideo.graphics.draw_utils import clamp
from uvideo.graphics.text_draw import draw_text_lines_in_box


def render_scroll_text(
    img: Image.Image,
    t: float,
    duration: float,
    lines: list[str],
    total_text_height: int,
    text_font: ImageFont.FreeTypeFont,
    opacity_multiplier: float = 1.0,
) -> None:
    """Render scrolling text for timestamp t."""
    start_y = config.TEXT_BOX_H + config.SCROLL_START_OFFSET
    end_y = -total_text_height - config.SCROLL_END_OFFSET

    progress = 0 if duration <= 0 else t / duration
    progress = clamp(progress, 0, 1)

    current_y = start_y + (end_y - start_y) * progress

    draw_text_lines_in_box(
        img,
        lines,
        text_font,
        top_y=current_y,
        center=False,
        opacity_multiplier=opacity_multiplier,
    )
