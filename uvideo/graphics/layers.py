from __future__ import annotations

from PIL import Image

from uvideo.config import (
    MIDDLE_LAYER_COLOR,
    MIDDLE_LAYER_ENABLED,
    MIDDLE_LAYER_H,
    MIDDLE_LAYER_MODE,
    MIDDLE_LAYER_OPACITY,
    MIDDLE_LAYER_W,
    MIDDLE_LAYER_X,
    MIDDLE_LAYER_Y,
    VIDEO_FADE_IN_SECONDS,
    VIDEO_FADE_OUT_SECONDS,
)
from uvideo.exceptions import ConfigError
from uvideo.graphics.draw_utils import clamp


def apply_middle_layer(img: Image.Image) -> None:
    """Composite the configured middle layer between background and text."""
    if not MIDDLE_LAYER_ENABLED:
        return

    if MIDDLE_LAYER_MODE != "solid":
        raise ConfigError(f"Unsupported MIDDLE_LAYER_MODE: {MIDDLE_LAYER_MODE}")

    alpha = int(255 * MIDDLE_LAYER_OPACITY)
    layer = Image.new("RGBA", (MIDDLE_LAYER_W, MIDDLE_LAYER_H), (*MIDDLE_LAYER_COLOR, alpha))
    img.alpha_composite(layer, (MIDDLE_LAYER_X, MIDDLE_LAYER_Y))


def get_video_fade_multiplier(t: float, duration: float) -> float:
    """Return brightness multiplier for whole-frame fade in/out."""
    multiplier = 1.0

    if VIDEO_FADE_IN_SECONDS > 0 and t < VIDEO_FADE_IN_SECONDS:
        multiplier = min(multiplier, t / VIDEO_FADE_IN_SECONDS)

    if VIDEO_FADE_OUT_SECONDS > 0:
        fade_start = max(0.0, duration - VIDEO_FADE_OUT_SECONDS)
        if t > fade_start:
            remaining = max(0.0, duration - t)
            multiplier = min(multiplier, remaining / VIDEO_FADE_OUT_SECONDS)

    return clamp(multiplier, 0.0, 1.0)


def get_text_fade_multiplier(t: float, duration: float, fade_in: float, fade_out: float) -> float:
    """Return opacity multiplier for the text layer."""
    multiplier = 1.0

    if fade_in > 0 and t < fade_in:
        multiplier = min(multiplier, t / fade_in)

    if fade_out > 0:
        fade_start = max(0.0, duration - fade_out)
        if t > fade_start:
            remaining = max(0.0, duration - t)
            multiplier = min(multiplier, remaining / fade_out)

    return clamp(multiplier, 0.0, 1.0)


def apply_video_fade(img: Image.Image, t: float, duration: float) -> None:
    """Apply full-frame fade by blending the frame toward black."""
    multiplier = get_video_fade_multiplier(t, duration)
    if multiplier >= 1.0:
        return

    black = Image.new("RGBA", img.size, (0, 0, 0, 255))
    faded = Image.blend(black, img, multiplier)
    img.paste(faded)
