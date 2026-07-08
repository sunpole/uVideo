from __future__ import annotations

from PIL import Image, ImageDraw, ImageFont

from uvideo.config import (
    SHOW_PAGE_NUMBER,
    TEXT_BOX_H,
    TEXT_BOX_W,
    TEXT_BOX_X,
    TEXT_BOX_Y,
    TEXT_COLOR,
    TEXT_LINE_GAP,
    TEXT_PADDING_Y,
    TEXT_STROKE_COLOR,
    TEXT_STROKE_WIDTH,
    VIDEO_W,
)
from uvideo.graphics.text_wrap import get_lines_layout


def draw_text_lines_in_box(
    base_img: Image.Image,
    lines: list[str],
    font: ImageFont.FreeTypeFont,
    top_y: float | None = None,
    center: bool = True,
    opacity: int = 255,
) -> None:
    """Draw centered text lines inside the configured text box."""
    box_layer = Image.new("RGBA", (TEXT_BOX_W, TEXT_BOX_H), (0, 0, 0, 0))
    box_draw = ImageDraw.Draw(box_layer)

    metrics, total_text_height = get_lines_layout(box_draw, lines, font)

    if center:
        current_y = (TEXT_BOX_H - total_text_height) / 2
    else:
        current_y = top_y if top_y is not None else TEXT_PADDING_Y

    for line, item in zip(lines, metrics):
        if line:
            bbox = item["bbox"]
            line_w = item["width"]
            line_h = item["height"]

            x = (TEXT_BOX_W - line_w) / 2

            draw_x = x - bbox[0]
            draw_y = current_y - bbox[1]

            box_draw.text(
                (draw_x, draw_y),
                line,
                font=font,
                fill=(*TEXT_COLOR, opacity),
                stroke_width=TEXT_STROKE_WIDTH,
                stroke_fill=(*TEXT_STROKE_COLOR, opacity),
            )

            current_y += line_h + TEXT_LINE_GAP
        else:
            current_y += item["height"] + TEXT_LINE_GAP

    base_img.alpha_composite(box_layer, (TEXT_BOX_X, TEXT_BOX_Y))


def draw_page_number(
    img: Image.Image,
    page_index: int,
    total_pages: int,
    label_font: ImageFont.FreeTypeFont,
) -> None:
    """Draw a page indicator under the text box."""
    if not SHOW_PAGE_NUMBER:
        return

    draw = ImageDraw.Draw(img)
    text = f"{page_index + 1} / {total_pages}"

    bbox = draw.textbbox((0, 0), text, font=label_font)
    text_w = bbox[2] - bbox[0]

    x = (VIDEO_W - text_w) / 2
    y = TEXT_BOX_Y + TEXT_BOX_H + 34

    draw.text(
        (x, y),
        text,
        font=label_font,
        fill=(180, 180, 180),
    )
