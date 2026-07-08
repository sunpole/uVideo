from __future__ import annotations

from pathlib import Path

from uvideo import config
from uvideo.constants import (
    FONT_PATHS,
    SUPPORTED_BACKGROUND_LAYER_MODES,
    SUPPORTED_HORIZONTAL_ALIGN,
    SUPPORTED_MIDDLE_LAYER_MODES,
    SUPPORTED_RENDER_MODES,
    SUPPORTED_TEXT_MODES,
    SUPPORTED_TEXT_TRANSFORMS,
    SUPPORTED_VERTICAL_ALIGN,
)
from uvideo.exceptions import ConfigError
from uvideo.paths import AUDIO_PATH, BACKGROUND_IMAGE_PATH, BACKGROUND_VIDEO_PATH


def validate_config() -> None:
    """Validate user-facing configuration before rendering starts."""
    _positive_int("VIDEO_W", config.VIDEO_W)
    _positive_int("VIDEO_H", config.VIDEO_H)
    _positive_int("FPS", config.FPS)
    _positive_int("TEXT_FONT_SIZE", config.TEXT_FONT_SIZE)
    _positive_int("PAGE_MAX_LINES", config.PAGE_MAX_LINES)

    _choice("RENDER_MODE", config.RENDER_MODE, SUPPORTED_RENDER_MODES)
    _choice("TEXT_MODE", config.TEXT_MODE, SUPPORTED_TEXT_MODES)
    _choice("TEXT_TRANSFORM", config.TEXT_TRANSFORM, SUPPORTED_TEXT_TRANSFORMS)
    _choice("TEXT_HORIZONTAL_ALIGN", config.TEXT_HORIZONTAL_ALIGN, SUPPORTED_HORIZONTAL_ALIGN)
    _choice("TEXT_VERTICAL_ALIGN", config.TEXT_VERTICAL_ALIGN, SUPPORTED_VERTICAL_ALIGN)
    _choice("BACKGROUND_LAYER_MODE", config.BACKGROUND_LAYER_MODE, SUPPORTED_BACKGROUND_LAYER_MODES)
    _choice("MIDDLE_LAYER_MODE", config.MIDDLE_LAYER_MODE, SUPPORTED_MIDDLE_LAYER_MODES)

    _non_negative("DURATION", config.DURATION)
    _non_negative("MIN_DURATION", config.MIN_DURATION)
    _non_negative("MAX_DURATION", config.MAX_DURATION)
    _non_negative("PREVIEW_SECOND", config.PREVIEW_SECOND)
    _non_negative("VIDEO_FADE_IN_SECONDS", config.VIDEO_FADE_IN_SECONDS)
    _non_negative("VIDEO_FADE_OUT_SECONDS", config.VIDEO_FADE_OUT_SECONDS)
    _non_negative("TEXT_FADE_IN_SECONDS", config.TEXT_FADE_IN_SECONDS)
    _non_negative("TEXT_FADE_OUT_SECONDS", config.TEXT_FADE_OUT_SECONDS)
    _non_negative("AUDIO_FADE_IN_SECONDS", config.AUDIO_FADE_IN_SECONDS)
    _non_negative("AUDIO_FADE_OUT_SECONDS", config.AUDIO_FADE_OUT_SECONDS)
    _non_negative("BACKGROUND_VIDEO_START", config.BACKGROUND_VIDEO_START)
    _non_negative("TEXT_LINE_GAP", config.TEXT_LINE_GAP)
    _non_negative("TEXT_STROKE_WIDTH", config.TEXT_STROKE_WIDTH)
    _non_negative("TEXT_PADDING_X", config.TEXT_PADDING_X)
    _non_negative("TEXT_PADDING_Y", config.TEXT_PADDING_Y)

    if config.MAX_DURATION < config.MIN_DURATION:
        raise ConfigError("MAX_DURATION must be greater than or equal to MIN_DURATION.")

    for name in (
        "TEXT_OPACITY",
        "TEXT_STROKE_OPACITY",
        "BACKGROUND_OPACITY",
        "BACKGROUND_VIDEO_OPACITY",
        "MIDDLE_LAYER_OPACITY",
        "AUDIO_VOLUME",
    ):
        _opacity(name, getattr(config, name))

    if not isinstance(config.VIDEO_BITRATE, str) or not config.VIDEO_BITRATE.strip():
        raise ConfigError("VIDEO_BITRATE must be a non-empty string.")

    if config.VIDEO_CODEC != "libx264":
        raise ConfigError("VIDEO_CODEC must remain 'libx264'. NVENC is not supported.")

    if config.TEXT_FONT_CUSTOM_PATH:
        if not Path(config.TEXT_FONT_CUSTOM_PATH).exists():
            raise ConfigError(f"TEXT_FONT_CUSTOM_PATH does not exist: {config.TEXT_FONT_CUSTOM_PATH}")
    elif config.TEXT_FONT_NAME.lower() not in FONT_PATHS:
        allowed = ", ".join(sorted(FONT_PATHS))
        raise ConfigError(f"Unknown TEXT_FONT_NAME: {config.TEXT_FONT_NAME}. Allowed: {allowed}")

    if config.TEXT_BOX_W <= 0 or config.TEXT_BOX_H <= 0:
        raise ConfigError("TEXT_BOX_W and TEXT_BOX_H must be positive.")

    if config.TEXT_PADDING_X < 0 or config.TEXT_PADDING_Y < 0:
        raise ConfigError("TEXT_PADDING_X and TEXT_PADDING_Y must be non-negative.")

    if config.MIDDLE_LAYER_ENABLED:
        _positive_int("MIDDLE_LAYER_W", config.MIDDLE_LAYER_W)
        _positive_int("MIDDLE_LAYER_H", config.MIDDLE_LAYER_H)

    if config.BACKGROUND_LAYER_MODE == "image" and not BACKGROUND_IMAGE_PATH.exists():
        raise ConfigError(f"BACKGROUND_LAYER_MODE='image' but file does not exist: {BACKGROUND_IMAGE_PATH}")

    if config.BACKGROUND_LAYER_MODE == "video" and not BACKGROUND_VIDEO_PATH.exists():
        raise ConfigError(f"BACKGROUND_LAYER_MODE='video' but file does not exist: {BACKGROUND_VIDEO_PATH}")

    if config.USE_AUDIO and not AUDIO_PATH.exists():
        raise ConfigError(f"USE_AUDIO=True but audio file does not exist: {AUDIO_PATH}")


def _choice(name: str, value: str, allowed: set[str]) -> None:
    if value not in allowed:
        raise ConfigError(f"{name} must be one of: {', '.join(sorted(allowed))}. Got: {value}")


def _positive_int(name: str, value: int) -> None:
    if not isinstance(value, int) or value <= 0:
        raise ConfigError(f"{name} must be a positive integer.")


def _non_negative(name: str, value: float) -> None:
    if value < 0:
        raise ConfigError(f"{name} must be non-negative.")


def _opacity(name: str, value: float) -> None:
    if not 0.0 <= value <= 1.0:
        raise ConfigError(f"{name} must be between 0.0 and 1.0.")
