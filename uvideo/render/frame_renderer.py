from __future__ import annotations

from collections.abc import Callable

import numpy as np
from PIL import ImageFont

from uvideo.config import TEXT_FADE_IN_SECONDS, TEXT_FADE_OUT_SECONDS, TEXT_LAYER_ENABLED, TEXT_MODE
from uvideo.constants import SUPPORTED_TEXT_MODES
from uvideo.exceptions import ConfigError
from uvideo.graphics.background import build_background_renderer
from uvideo.graphics.debug_layout import draw_debug_layout
from uvideo.graphics.layers import apply_middle_layer, apply_video_fade, get_text_fade_multiplier
from uvideo.render.text_data import TextData
from uvideo.text_modes.pages_mode import render_pages_text
from uvideo.text_modes.scroll_mode import render_scroll_text
from uvideo.text_modes.static_mode import render_static_text
from uvideo.text_modes.typewriter_mode import render_typewriter_text


def build_frame_renderer(
    text: str,
    duration: float,
    text_font: ImageFont.FreeTypeFont,
    label_font: ImageFont.FreeTypeFont,
    text_data: TextData,
) -> Callable[[float], np.ndarray]:
    """Build the MoviePy make_frame(t) callback."""
    make_background, cleanup = build_background_renderer(duration)

    def make_frame(t: float) -> np.ndarray:
        img = make_background(t)

        apply_middle_layer(img)
        draw_debug_layout(img, label_font)

        if TEXT_LAYER_ENABLED:
            opacity_multiplier = get_text_fade_multiplier(
                t,
                duration,
                TEXT_FADE_IN_SECONDS,
                TEXT_FADE_OUT_SECONDS,
            )
            _render_text_layer(
                img,
                t,
                text,
                duration,
                text_font,
                label_font,
                text_data,
                opacity_multiplier,
            )

        apply_video_fade(img, t, duration)

        return np.array(img.convert("RGB"))

    setattr(make_frame, "_uvideo_cleanup", cleanup)
    return make_frame


def _render_text_layer(
    img,
    t: float,
    text: str,
    duration: float,
    text_font: ImageFont.FreeTypeFont,
    label_font: ImageFont.FreeTypeFont,
    text_data: TextData,
    opacity_multiplier: float,
) -> None:
    if TEXT_MODE == "static":
        render_static_text(
            img,
            text_data["lines"],
            text_font,
            opacity_multiplier=opacity_multiplier,
        )

    elif TEXT_MODE == "pages":
        render_pages_text(
            img,
            t,
            text_data["pages"],
            text_font,
            label_font,
            opacity_multiplier=opacity_multiplier,
        )

    elif TEXT_MODE == "scroll":
        render_scroll_text(
            img,
            t,
            duration,
            text_data["lines"],
            text_data["total_text_height"],
            text_font,
            opacity_multiplier=opacity_multiplier,
        )

    elif TEXT_MODE == "typewriter":
        render_typewriter_text(
            img,
            t,
            text,
            text_font,
            opacity_multiplier=opacity_multiplier,
        )

    else:
        raise ConfigError(
            f"Unknown TEXT_MODE: {TEXT_MODE}. Allowed: {', '.join(sorted(SUPPORTED_TEXT_MODES))}"
        )
