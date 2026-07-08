from __future__ import annotations

from collections.abc import Callable

import numpy as np
from PIL import ImageFont

from uvideo.config import TEXT_MODE
from uvideo.constants import SUPPORTED_TEXT_MODES
from uvideo.exceptions import ConfigError
from uvideo.graphics.background import create_base_background
from uvideo.graphics.debug_layout import draw_debug_layout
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
    base_background = create_base_background()

    def make_frame(t: float) -> np.ndarray:
        img = base_background.copy()
        draw_debug_layout(img, label_font)

        if TEXT_MODE == "static":
            render_static_text(img, text_data["lines"], text_font)

        elif TEXT_MODE == "pages":
            render_pages_text(
                img,
                t,
                text_data["pages"],
                text_font,
                label_font,
            )

        elif TEXT_MODE == "scroll":
            render_scroll_text(
                img,
                t,
                duration,
                text_data["lines"],
                text_data["total_text_height"],
                text_font,
            )

        elif TEXT_MODE == "typewriter":
            render_typewriter_text(img, t, text, text_font)

        else:
            raise ConfigError(
                f"Неизвестный TEXT_MODE: {TEXT_MODE}. "
                f"Допустимо: {', '.join(sorted(SUPPORTED_TEXT_MODES))}"
            )

        return np.array(img.convert("RGB"))

    return make_frame
