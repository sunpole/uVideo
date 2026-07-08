from __future__ import annotations

from typing import TypedDict

from PIL import Image, ImageDraw, ImageFont

from uvideo.config import (
    PAGE_MAX_LINES,
    TEXT_BOX_W,
    TEXT_PADDING_X,
    VIDEO_H,
    VIDEO_W,
)
from uvideo.graphics.text_wrap import (
    LineMetric,
    get_lines_layout,
    split_lines_to_pages,
    wrap_text_by_pixels,
)


class TextData(TypedDict):
    lines: list[str]
    metrics: list[LineMetric]
    total_text_height: int
    pages: list[list[str]]


def prepare_text_data(text: str, text_font: ImageFont.FreeTypeFont) -> TextData:
    """Prepare wrapped lines, line metrics, and pages for rendering."""
    temp_img = Image.new("RGBA", (VIDEO_W, VIDEO_H), (0, 0, 0, 0))
    temp_draw = ImageDraw.Draw(temp_img)

    max_text_width = TEXT_BOX_W - TEXT_PADDING_X * 2
    lines = wrap_text_by_pixels(temp_draw, text, text_font, max_text_width)
    metrics, total_text_height = get_lines_layout(temp_draw, lines, text_font)
    pages = split_lines_to_pages(lines, PAGE_MAX_LINES)

    return {
        "lines": lines,
        "metrics": metrics,
        "total_text_height": total_text_height,
        "pages": pages,
    }
