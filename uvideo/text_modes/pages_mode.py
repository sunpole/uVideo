from __future__ import annotations

from PIL import Image, ImageFont

from uvideo.config import PAGE_SECONDS
from uvideo.graphics.text_draw import draw_page_number, draw_text_lines_in_box


def render_pages_text(
    img: Image.Image,
    t: float,
    pages: list[list[str]],
    text_font: ImageFont.FreeTypeFont,
    label_font: ImageFont.FreeTypeFont,
    opacity_multiplier: float = 1.0,
) -> None:
    """Render the current text page for timestamp t."""
    total_pages = max(1, len(pages))

    page_index = int(t // PAGE_SECONDS)
    page_index = min(page_index, total_pages - 1)

    draw_text_lines_in_box(
        img,
        pages[page_index],
        text_font,
        center=True,
        opacity_multiplier=opacity_multiplier,
    )

    draw_page_number(img, page_index, total_pages, label_font)
