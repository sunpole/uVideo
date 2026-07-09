from __future__ import annotations

from PIL import Image, ImageDraw, ImageFont

from uvideo import config
from uvideo.graphics.draw_utils import draw_dashed_rectangle


def draw_debug_layout(img: Image.Image, label_font: ImageFont.FreeTypeFont) -> None:
    """Draw canvas, safe-zone, and text-box debug overlays."""
    if not config.DEBUG_MODE:
        return

    draw = ImageDraw.Draw(img)

    if config.SHOW_FULL_CANVAS_FRAME:
        draw.rectangle(
            (0, 0, config.VIDEO_W - 1, config.VIDEO_H - 1),
            outline=config.FULL_CANVAS_FRAME_COLOR,
            width=4,
        )

    if config.SHOW_DEBUG_LABELS:
        draw.text(
            (24, 24),
            f"FULL CANVAS: {config.VIDEO_W}x{config.VIDEO_H}",
            font=label_font,
            fill=config.DEBUG_LABEL_COLOR,
        )

    if config.SHOW_SAFE_FRAMES:
        for margin, color, label in config.SAFE_FRAMES:
            x1 = margin
            y1 = margin
            x2 = config.VIDEO_W - margin
            y2 = config.VIDEO_H - margin

            draw.rectangle((x1, y1, x2, y2), outline=color, width=5)

            if config.SHOW_DEBUG_LABELS:
                draw.text((x1 + 12, y1 + 10), label, font=label_font, fill=color)

    if config.SHOW_TEXT_BOX_DEBUG:
        draw_dashed_rectangle(
            draw,
            (
                config.TEXT_BOX_X,
                config.TEXT_BOX_Y,
                config.TEXT_BOX_X + config.TEXT_BOX_W,
                config.TEXT_BOX_Y + config.TEXT_BOX_H,
            ),
            color=config.TEXT_BOX_DEBUG_COLOR,
            width=config.TEXT_BOX_DEBUG_WIDTH,
            dash=config.TEXT_BOX_DEBUG_DASH,
            gap=config.TEXT_BOX_DEBUG_GAP,
        )

        if config.SHOW_DEBUG_LABELS:
            draw.text(
                (config.TEXT_BOX_X + 12, config.TEXT_BOX_Y - 38),
                f"TEXT BOX: {config.TEXT_BOX_W}x{config.TEXT_BOX_H}",
                font=label_font,
                fill=config.TEXT_BOX_DEBUG_COLOR,
            )
