from __future__ import annotations

import logging
import math
from collections.abc import Callable

import numpy as np
from moviepy import VideoFileClip
from PIL import Image, ImageEnhance

from uvideo import config
from uvideo.constants import SUPPORTED_BACKGROUND_LAYER_MODES
from uvideo.exceptions import AssetNotFoundError, ConfigError
from uvideo.graphics.draw_utils import clamp
from uvideo.paths import background_image_path, background_video_path

logger = logging.getLogger(__name__)

BackgroundRenderer = Callable[[float], Image.Image]
CleanupCallback = Callable[[], None]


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
    """Create one configured static background frame."""
    renderer, cleanup = build_background_renderer(duration=1.0)
    try:
        return renderer(0)
    finally:
        cleanup()


def build_background_renderer(duration: float) -> tuple[BackgroundRenderer, CleanupCallback]:
    """Build a background renderer for color, image, or video layer modes."""
    if config.BACKGROUND_LAYER_MODE not in SUPPORTED_BACKGROUND_LAYER_MODES:
        raise ConfigError(
            f"Unknown BACKGROUND_LAYER_MODE: {config.BACKGROUND_LAYER_MODE}. "
            f"Allowed: {', '.join(sorted(SUPPORTED_BACKGROUND_LAYER_MODES))}"
        )

    if config.BACKGROUND_LAYER_MODE == "image":
        base = _create_image_background()
        return lambda _t: base.copy(), _noop

    if config.BACKGROUND_LAYER_MODE == "video":
        return _build_video_background_renderer(duration)

    base = _create_color_background()
    return lambda _t: base.copy(), _noop


def _create_color_background() -> Image.Image:
    img = Image.new("RGB", (config.VIDEO_W, config.VIDEO_H), config.BACKGROUND_COLOR)
    img = _apply_opacity_over_black(img, config.BACKGROUND_OPACITY)
    return _apply_legacy_dark_overlay(img).convert("RGBA")


def _create_image_background() -> Image.Image:
    path = background_image_path()
    if not path.exists():
        raise AssetNotFoundError(f"Background image not found: {path}")

    img = Image.open(path).convert("RGB")
    img = cover_resize_image(img, config.VIDEO_W, config.VIDEO_H)
    img = _enhance_image(
        img,
        brightness=config.BACKGROUND_IMAGE_BRIGHTNESS,
        contrast=config.BACKGROUND_IMAGE_CONTRAST,
        saturation=config.BACKGROUND_IMAGE_SATURATION,
        gamma=config.BACKGROUND_IMAGE_GAMMA,
    )
    img = _apply_opacity_over_black(img, config.BACKGROUND_OPACITY)
    return _apply_legacy_dark_overlay(img).convert("RGBA")


def _build_video_background_renderer(duration: float) -> tuple[BackgroundRenderer, CleanupCallback]:
    path = background_video_path()
    if not path.exists():
        raise AssetNotFoundError(f"Background video not found: {path}")

    clip = VideoFileClip(str(path), audio=False)
    clip_duration = float(clip.duration or duration or 1.0)
    logger.info("Using video background: %s", path)

    def make_background(t: float) -> Image.Image:
        source_t = config.BACKGROUND_VIDEO_START + max(0.0, t)
        if clip_duration > 0:
            source_t = source_t % clip_duration

        frame = clip.get_frame(source_t)
        img = Image.fromarray(frame).convert("RGB")
        img = cover_resize_image(img, config.VIDEO_W, config.VIDEO_H)
        img = _enhance_image(
            img,
            brightness=config.BACKGROUND_VIDEO_BRIGHTNESS,
            contrast=config.BACKGROUND_VIDEO_CONTRAST,
            saturation=config.BACKGROUND_VIDEO_SATURATION,
            gamma=1.0,
        )
        img = _apply_opacity_over_black(img, config.BACKGROUND_VIDEO_OPACITY)
        return _apply_legacy_dark_overlay(img).convert("RGBA")

    return make_background, clip.close


def _enhance_image(
    img: Image.Image,
    brightness: float,
    contrast: float,
    saturation: float,
    gamma: float,
) -> Image.Image:
    img = ImageEnhance.Brightness(img).enhance(brightness)
    img = ImageEnhance.Contrast(img).enhance(contrast)
    img = ImageEnhance.Color(img).enhance(saturation)

    if gamma != 1.0:
        gamma = max(0.01, gamma)
        arr = np.asarray(img).astype(np.float32) / 255.0
        arr = np.power(arr, 1.0 / gamma)
        img = Image.fromarray(np.uint8(np.clip(arr * 255.0, 0, 255)))

    return img


def _apply_opacity_over_black(img: Image.Image, opacity: float) -> Image.Image:
    opacity = clamp(opacity, 0.0, 1.0)
    if opacity >= 1.0:
        return img

    black = Image.new("RGB", img.size, (0, 0, 0))
    return Image.blend(black, img, opacity)


def _apply_legacy_dark_overlay(img: Image.Image) -> Image.Image:
    if config.DARK_OVERLAY_OPACITY <= 0:
        return img

    black = Image.new("RGB", (config.VIDEO_W, config.VIDEO_H), (0, 0, 0))
    return Image.blend(img, black, config.DARK_OVERLAY_OPACITY)


def _noop() -> None:
    return None
