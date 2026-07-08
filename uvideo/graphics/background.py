from __future__ import annotations

import math

from PIL import Image, ImageEnhance

from uvideo.config import (
    BACKGROUND_COLOR,
    BACKGROUND_IMAGE_BRIGHTNESS,
    BACKGROUND_IMAGE_CONTRAST,
    BACKGROUND_MODE,
    DARK_OVERLAY_OPACITY,
    VIDEO_H,
    VIDEO_W,
)
from uvideo.constants import SUPPORTED_BACKGROUND_MODES
from uvideo.exceptions import AssetNotFoundError, ConfigError
from uvideo.paths import BACKGROUND_IMAGE_PATH


def cover_resize_image(img: Image.Image, target_w: int, target_h: int) -> Image.Image:
    """Resize and crop an image so it fully covers the target canvas."""
    source_w, source_h = img.size
    scale = max(target_w / source_w, target_h / source_h)

    new_w = math.ceil(source_w * scale)
    new_h = math.ceil(source_h * scale)

    img = img.resize((new_w, new_h), Image.LANCZOS)

    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2

    return img.crop((left, top, left + target_w, top + target_h))


def create_base_background() -> Image.Image:
    """Create the configured color or image background for a video frame."""
    if BACKGROUND_MODE not in SUPPORTED_BACKGROUND_MODES:
        raise ConfigError(
            f"Unknown BACKGROUND_MODE: {BACKGROUND_MODE}. "
            f"Allowed: {', '.join(sorted(SUPPORTED_BACKGROUND_MODES))}"
        )

    if BACKGROUND_MODE == "image":
        if not BACKGROUND_IMAGE_PATH.exists():
            raise AssetNotFoundError(
                f"Не найдена картинка фона: {BACKGROUND_IMAGE_PATH}"
            )

        img = Image.open(BACKGROUND_IMAGE_PATH).convert("RGB")
        img = cover_resize_image(img, VIDEO_W, VIDEO_H)

        img = ImageEnhance.Brightness(img).enhance(BACKGROUND_IMAGE_BRIGHTNESS)
        img = ImageEnhance.Contrast(img).enhance(BACKGROUND_IMAGE_CONTRAST)

    else:
        img = Image.new("RGB", (VIDEO_W, VIDEO_H), BACKGROUND_COLOR)

    if DARK_OVERLAY_OPACITY > 0:
        overlay = Image.new("RGB", (VIDEO_W, VIDEO_H), (0, 0, 0))
        img = Image.blend(img, overlay, DARK_OVERLAY_OPACITY)

    return img.convert("RGBA")
