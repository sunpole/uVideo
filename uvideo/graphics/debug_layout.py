from __future__ import annotations

from PIL import Image, ImageDraw, ImageFont

from uvideo.config import (
    DEBUG_LABEL_COLOR,
    DEBUG_MODE,
    FULL_CANVAS_FRAME_COLOR,
    SAFE_FRAMES,
    SHOW_DEBUG_LABELS,
    SHOW_FULL_CANVAS_FRAME,
    SHOW_SAFE_FRAMES,
    SHOW_TEXT_BOX_DEBUG,
    TEXT_BOX_DEBUG_COLOR,
    TEXT_BOX_DEBUG_DASH,
    TEXT_BOX_DEBUG_GAP,
    TEXT_BOX_DEBUG_WIDTH,
    TEXT_BOX_H,
    TEXT_BOX_W,
    TEXT_BOX_X,
    TEXT_BOX_Y,
    VIDEO_H,
    VIDEO_W,
)
from uvideo.graphics.draw_utils import draw_dashed_rectangle


def draw_debug_layout(img: Image.Image, label_font: ImageFont.FreeTypeFont) -> None:
    """Draw canvas, safe-zone, and text-box debug overlays."""
    if not DEBUG_MODE:
        return

    draw = ImageDraw.Draw(img)

    if SHOW_FULL_CANVAS_FRAME:
        draw.rectangle(
            (0, 0, VIDEO_W - 1, VIDEO_H - 1),
            outline=FULL_CANVAS_FRAME_COLOR,
            width=4,
        )

    if SHOW_DEBUG_LABELS:
        draw.text(
            (24, 24),
            f"FULL CANVAS: {VIDEO_W}x{VIDEO_H}",
            font=label_font,
            fill=DEBUG_LABEL_COLOR,
        )

    if SHOW_SAFE_FRAMES:
        for margin, color, label in SAFE_FRAMES:
            x1 = margin
            y1 = margin
            x2 = VIDEO_W - margin
            y2 = VIDEO_H - margin

            draw.rectangle(
                (x1, y1, x2, y2),
                outline=color,
                width=5,
            )

            if SHOW_DEBUG_LABELS:
                draw.text(
                    (x1 + 12, y1 + 10),
                    label,
                    font=label_font,
                    fill=color,
                )

    if SHOW_TEXT_BOX_DEBUG:
        draw_dashed_rectangle(
            draw,
            (
                TEXT_BOX_X,
                TEXT_BOX_Y,
                TEXT_BOX_X + TEXT_BOX_W,
                TEXT_BOX_Y + TEXT_BOX_H,
            ),
            color=TEXT_BOX_DEBUG_COLOR,
            width=TEXT_BOX_DEBUG_WIDTH,
            dash=TEXT_BOX_DEBUG_DASH,
            gap=TEXT_BOX_DEBUG_GAP,
        )

        if SHOW_DEBUG_LABELS:
            draw.text(
                (TEXT_BOX_X + 12, TEXT_BOX_Y - 38),
                f"TEXT BOX: {TEXT_BOX_W}x{TEXT_BOX_H}",
                font=label_font,
                fill=TEXT_BOX_DEBUG_COLOR,
            )
