from __future__ import annotations

from typing import TypedDict

from PIL import ImageDraw, ImageFont

from uvideo.config import TEXT_LINE_GAP, TEXT_STROKE_ENABLED, TEXT_STROKE_WIDTH


class LineMetric(TypedDict):
    bbox: tuple[int, int, int, int]
    width: int
    height: int


def get_effective_stroke_width() -> int:
    """Return stroke width only when stroke rendering is enabled."""
    return TEXT_STROKE_WIDTH if TEXT_STROKE_ENABLED else 0


def wrap_text_by_pixels(
    draw: ImageDraw.ImageDraw,
    text: str,
    font: ImageFont.FreeTypeFont,
    max_width: int,
) -> list[str]:
    """Wrap text into lines based on rendered pixel width."""
    result_lines = []
    stroke_width = get_effective_stroke_width()

    for paragraph in text.splitlines():
        paragraph = paragraph.strip()

        if not paragraph:
            result_lines.append("")
            continue

        words = paragraph.split()
        current_line = ""

        for word in words:
            test_line = word if not current_line else current_line + " " + word
            bbox = draw.textbbox(
                (0, 0),
                test_line,
                font=font,
                stroke_width=stroke_width,
            )
            test_width = bbox[2] - bbox[0]

            if test_width <= max_width:
                current_line = test_line
            else:
                if current_line:
                    result_lines.append(current_line)
                current_line = word

        if current_line:
            result_lines.append(current_line)

    return result_lines


def get_line_metrics(
    draw: ImageDraw.ImageDraw,
    line: str,
    font: ImageFont.FreeTypeFont,
) -> LineMetric:
    """Measure a rendered text line."""
    if not line:
        empty_height = int(font.size * 0.55)
        return {
            "bbox": (0, 0, 0, empty_height),
            "width": 0,
            "height": empty_height,
        }

    bbox = draw.textbbox(
        (0, 0),
        line,
        font=font,
        stroke_width=get_effective_stroke_width(),
    )

    return {
        "bbox": bbox,
        "width": bbox[2] - bbox[0],
        "height": bbox[3] - bbox[1],
    }


def get_lines_layout(
    draw: ImageDraw.ImageDraw,
    lines: list[str],
    font: ImageFont.FreeTypeFont,
) -> tuple[list[LineMetric], int]:
    """Return metrics for all lines and their total stacked height."""
    metrics = []
    total_height = 0

    for index, line in enumerate(lines):
        item = get_line_metrics(draw, line, font)
        metrics.append(item)
        total_height += item["height"]

        if index < len(lines) - 1:
            total_height += TEXT_LINE_GAP

    return metrics, total_height


def split_lines_to_pages(lines: list[str], max_lines: int) -> list[list[str]]:
    """Split wrapped lines into fixed-size pages."""
    pages = []
    current = []

    for line in lines:
        current.append(line)

        if len(current) >= max_lines:
            pages.append(current)
            current = []

    if current:
        pages.append(current)

    return pages
