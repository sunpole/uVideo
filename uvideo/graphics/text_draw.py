from __future__ import annotations

from PIL import Image, ImageDraw, ImageFont

from uvideo import config
from uvideo.graphics.text_wrap import get_effective_stroke_width, get_lines_layout


def draw_text_lines_in_box(
    base_img: Image.Image,
    lines: list[str],
    font: ImageFont.FreeTypeFont,
    top_y: float | None = None,
    center: bool = True,
    opacity_multiplier: float = 1.0,
) -> None:
    """Draw text lines inside the configured text box."""
    box_layer = Image.new("RGBA", (config.TEXT_BOX_W, config.TEXT_BOX_H), (0, 0, 0, 0))
    box_draw = ImageDraw.Draw(box_layer)

    metrics, total_text_height = get_lines_layout(box_draw, lines, font)

    if not center:
        current_y = top_y if top_y is not None else config.TEXT_PADDING_Y
    elif config.TEXT_VERTICAL_ALIGN == "top":
        current_y = config.TEXT_PADDING_Y
    elif config.TEXT_VERTICAL_ALIGN == "bottom":
        current_y = config.TEXT_BOX_H - config.TEXT_PADDING_Y - total_text_height
    else:
        current_y = (config.TEXT_BOX_H - total_text_height) / 2

    text_alpha = int(255 * _clamp_opacity(config.TEXT_OPACITY * opacity_multiplier))
    stroke_alpha = int(255 * _clamp_opacity(config.TEXT_STROKE_OPACITY * opacity_multiplier))
    stroke_width = get_effective_stroke_width()

    for line, item in zip(lines, metrics):
        if line:
            bbox = item["bbox"]
            line_w = item["width"]
            line_h = item["height"]

            x = _line_x(line, line_w)
            draw_x = x - bbox[0]
            draw_y = current_y - bbox[1]

            if config.TEXT_HORIZONTAL_ALIGN == "justify" and " " in line.strip():
                _draw_justified_line(
                    box_draw,
                    line,
                    draw_y,
                    font,
                    text_alpha,
                    stroke_alpha,
                    stroke_width,
                )
            else:
                box_draw.text(
                    (draw_x, draw_y),
                    line,
                    font=font,
                    fill=(*config.TEXT_COLOR, text_alpha),
                    stroke_width=stroke_width,
                    stroke_fill=(*config.TEXT_STROKE_COLOR, stroke_alpha),
                )

            current_y += line_h + config.TEXT_LINE_GAP
        else:
            current_y += item["height"] + config.TEXT_LINE_GAP

    base_img.alpha_composite(box_layer, (config.TEXT_BOX_X, config.TEXT_BOX_Y))


def draw_page_number(
    img: Image.Image,
    page_index: int,
    total_pages: int,
    label_font: ImageFont.FreeTypeFont,
) -> None:
    """Draw a page indicator under the text box."""
    if not config.SHOW_PAGE_NUMBER:
        return

    draw = ImageDraw.Draw(img)
    text = f"{page_index + 1} / {total_pages}"

    bbox = draw.textbbox((0, 0), text, font=label_font)
    text_w = bbox[2] - bbox[0]

    x = (config.VIDEO_W - text_w) / 2
    y = config.TEXT_BOX_Y + config.TEXT_BOX_H + 34

    draw.text((x, y), text, font=label_font, fill=(180, 180, 180))


def _line_x(line: str, line_w: int) -> float:
    if config.TEXT_HORIZONTAL_ALIGN == "left":
        return config.TEXT_PADDING_X
    if config.TEXT_HORIZONTAL_ALIGN == "right":
        return config.TEXT_BOX_W - config.TEXT_PADDING_X - line_w
    if config.TEXT_HORIZONTAL_ALIGN == "justify" and " " in line.strip():
        return config.TEXT_PADDING_X
    return (config.TEXT_BOX_W - line_w) / 2


def _draw_justified_line(
    draw: ImageDraw.ImageDraw,
    line: str,
    y: float,
    font: ImageFont.FreeTypeFont,
    text_alpha: int,
    stroke_alpha: int,
    stroke_width: int,
) -> None:
    words = line.split()
    if len(words) <= 1:
        draw.text(
            (config.TEXT_PADDING_X, y),
            line,
            font=font,
            fill=(*config.TEXT_COLOR, text_alpha),
            stroke_width=stroke_width,
            stroke_fill=(*config.TEXT_STROKE_COLOR, stroke_alpha),
        )
        return

    available_width = config.TEXT_BOX_W - config.TEXT_PADDING_X * 2
    word_widths = []
    for word in words:
        bbox = draw.textbbox((0, 0), word, font=font, stroke_width=stroke_width)
        word_widths.append(bbox[2] - bbox[0])

    total_words_width = sum(word_widths)
    gap_count = len(words) - 1
    space_width = max(0, (available_width - total_words_width) / gap_count)

    x = config.TEXT_PADDING_X
    for word, word_w in zip(words, word_widths):
        draw.text(
            (x, y),
            word,
            font=font,
            fill=(*config.TEXT_COLOR, text_alpha),
            stroke_width=stroke_width,
            stroke_fill=(*config.TEXT_STROKE_COLOR, stroke_alpha),
        )
        x += word_w + space_width


def _clamp_opacity(value: float) -> float:
    return max(0.0, min(1.0, value))
