from __future__ import annotations

from PIL import Image, ImageDraw, ImageFont

from uvideo.config import (
    TEXT_BOX_W,
    TEXT_PADDING_X,
    TYPEWRITER_CHARS_PER_SECOND,
    TYPEWRITER_CURSOR,
    TYPEWRITER_SHOW_CURSOR,
    VIDEO_H,
    VIDEO_W,
)
from uvideo.graphics.draw_utils import clamp
from uvideo.graphics.text_draw import draw_text_lines_in_box
from uvideo.graphics.text_wrap import wrap_text_by_pixels


def render_typewriter_text(
    img,
    t: float,
    text: str,
    text_font: ImageFont.FreeTypeFont,
    opacity_multiplier: float = 1.0,
) -> None:
    """Render text with a typewriter reveal effect."""
    char_count = int(t * TYPEWRITER_CHARS_PER_SECOND)
    char_count = int(clamp(char_count, 0, len(text)))

    visible_text = text[:char_count]

    if TYPEWRITER_SHOW_CURSOR and char_count < len(text):
        visible_text += TYPEWRITER_CURSOR

    temp_draw = ImageDraw.Draw(Image.new("RGBA", (VIDEO_W, VIDEO_H)))
    max_text_width = TEXT_BOX_W - TEXT_PADDING_X * 2
    visible_lines = wrap_text_by_pixels(
        temp_draw,
        visible_text,
        text_font,
        max_text_width,
    )

    draw_text_lines_in_box(
        img,
        visible_lines,
        text_font,
        center=True,
        opacity_multiplier=opacity_multiplier,
    )
