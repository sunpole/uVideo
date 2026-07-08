from __future__ import annotations

from PIL import Image, ImageFont

from uvideo.graphics.text_draw import draw_text_lines_in_box


def render_static_text(
    img: Image.Image,
    lines: list[str],
    text_font: ImageFont.FreeTypeFont,
    opacity_multiplier: float = 1.0,
) -> None:
    """Render all text centered in the text box."""
    draw_text_lines_in_box(
        img,
        lines,
        text_font,
        center=True,
        opacity_multiplier=opacity_multiplier,
    )
