from __future__ import annotations

from pathlib import Path

from uvideo import config
from uvideo.constants import (
    FONT_PATHS,
    SUPPORTED_BACKGROUND_LAYER_MODES,
    SUPPORTED_BACKGROUND_VIDEO_AUDIO_MODES,
    SUPPORTED_HORIZONTAL_ALIGN,
    SUPPORTED_MIDDLE_LAYER_MODES,
    SUPPORTED_RENDER_MODES,
    SUPPORTED_SUBTITLES_FORMATS,
    SUPPORTED_SUBTITLES_MODES,
    SUPPORTED_TEXT_MODES,
    SUPPORTED_TEXT_TRANSFORMS,
    SUPPORTED_VERTICAL_ALIGN,
)
from uvideo.exceptions import ConfigError
from uvideo.paths import (
    audio_path,
    background_image_path,
    background_video_path,
    history_dir,
    template_path,
)


def validate_config() -> None:
    """Validate user-facing configuration before rendering starts."""
    for name in (
        "BATCH_MODE",
        "BATCH_SKIP_EMPTY_TEXTS",
        "BATCH_CONTINUE_ON_ERROR",
        "BATCH_SAVE_INDIVIDUAL_PREVIEWS",
        "USE_TEMPLATE",
        "HISTORY_ENABLED",
        "USE_AUDIO",
        "AUDIO_LOOP_IF_SHORT",
        "AUDIO_CUT_IF_LONG",
        "SUBTITLES_ENABLED",
    ):
        _bool(name, getattr(config, name))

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
    _choice(
        "BACKGROUND_VIDEO_AUDIO_MODE",
        config.BACKGROUND_VIDEO_AUDIO_MODE,
        SUPPORTED_BACKGROUND_VIDEO_AUDIO_MODES,
    )
    _choice("SUBTITLES_FORMAT", config.SUBTITLES_FORMAT, SUPPORTED_SUBTITLES_FORMATS)
    _choice("SUBTITLES_MODE", config.SUBTITLES_MODE, SUPPORTED_SUBTITLES_MODES)

    for name in (
        "DURATION",
        "MIN_DURATION",
        "MAX_DURATION",
        "PREVIEW_SECOND",
        "VIDEO_FADE_IN_SECONDS",
        "VIDEO_FADE_OUT_SECONDS",
        "TEXT_FADE_IN_SECONDS",
        "TEXT_FADE_OUT_SECONDS",
        "AUDIO_FADE_IN_SECONDS",
        "AUDIO_FADE_OUT_SECONDS",
        "OUTPUT_AUDIO_FADE_IN_SECONDS",
        "OUTPUT_AUDIO_FADE_OUT_SECONDS",
        "BACKGROUND_VIDEO_START",
        "TEXT_LINE_GAP",
        "TEXT_STROKE_WIDTH",
        "TEXT_PADDING_X",
        "TEXT_PADDING_Y",
    ):
        _non_negative(name, getattr(config, name))

    if config.MAX_DURATION < config.MIN_DURATION:
        raise ConfigError("MAX_DURATION must be greater than or equal to MIN_DURATION.")

    for name in (
        "TEXT_OPACITY",
        "TEXT_STROKE_OPACITY",
        "BACKGROUND_OPACITY",
        "BACKGROUND_VIDEO_OPACITY",
        "MIDDLE_LAYER_OPACITY",
        "AUDIO_VOLUME",
        "BACKGROUND_VIDEO_AUDIO_VOLUME",
        "EXTERNAL_AUDIO_VOLUME",
    ):
        _opacity(name, getattr(config, name))

    for name in (
        "VIDEO_BITRATE",
        "OUTPUT_VIDEO_NAME",
        "PREVIEW_OUTPUT_NAME",
        "BATCH_INPUT_DIR_NAME",
        "BATCH_OUTPUT_NAME_PATTERN",
        "BATCH_PREVIEW_NAME_PATTERN",
        "TEMPLATE_NAME",
        "TEMPLATES_DIR_NAME",
        "HISTORY_DIR_NAME",
        "HISTORY_FILE_NAME",
        "SUBTITLES_OUTPUT_NAME_PATTERN",
    ):
        _non_empty_string(name, getattr(config, name))

    if "h264_nvenc" in config.VIDEO_CODEC.lower():
        raise ConfigError("h264_nvenc is not supported. Use VIDEO_CODEC='libx264'.")

    if config.VIDEO_CODEC != "libx264":
        raise ConfigError("VIDEO_CODEC must remain 'libx264'.")

    _validate_pattern("BATCH_OUTPUT_NAME_PATTERN", config.BATCH_OUTPUT_NAME_PATTERN)
    _validate_pattern("BATCH_PREVIEW_NAME_PATTERN", config.BATCH_PREVIEW_NAME_PATTERN)
    _validate_pattern("SUBTITLES_OUTPUT_NAME_PATTERN", config.SUBTITLES_OUTPUT_NAME_PATTERN)

    if config.TEXT_FONT_CUSTOM_PATH:
        if not Path(config.TEXT_FONT_CUSTOM_PATH).exists():
            raise ConfigError(f"TEXT_FONT_CUSTOM_PATH does not exist: {config.TEXT_FONT_CUSTOM_PATH}")
    elif config.TEXT_FONT_NAME.lower() not in FONT_PATHS:
        allowed = ", ".join(sorted(FONT_PATHS))
        raise ConfigError(f"Unknown TEXT_FONT_NAME: {config.TEXT_FONT_NAME}. Allowed: {allowed}")

    if config.TEXT_BOX_W <= 0 or config.TEXT_BOX_H <= 0:
        raise ConfigError("TEXT_BOX_W and TEXT_BOX_H must be positive.")

    if config.MIDDLE_LAYER_ENABLED:
        _positive_int("MIDDLE_LAYER_W", config.MIDDLE_LAYER_W)
        _positive_int("MIDDLE_LAYER_H", config.MIDDLE_LAYER_H)

    if config.BACKGROUND_LAYER_MODE == "image" and not background_image_path().exists():
        raise ConfigError(f"BACKGROUND_LAYER_MODE='image' but file does not exist: {background_image_path()}")

    if config.BACKGROUND_LAYER_MODE == "video" and not background_video_path().exists():
        raise ConfigError(f"BACKGROUND_LAYER_MODE='video' but file does not exist: {background_video_path()}")

    if config.USE_AUDIO and not audio_path().exists():
        raise ConfigError(f"USE_AUDIO=True but audio file does not exist: {audio_path()}")

    if config.USE_TEMPLATE and not template_path().exists():
        raise ConfigError(f"USE_TEMPLATE=True but template file does not exist: {template_path()}")

    if config.HISTORY_ENABLED:
        history_dir().mkdir(parents=True, exist_ok=True)


def _choice(name: str, value: str, allowed: set[str]) -> None:
    if value not in allowed:
        raise ConfigError(f"{name} must be one of: {', '.join(sorted(allowed))}. Got: {value}")


def _bool(name: str, value: bool) -> None:
    if not isinstance(value, bool):
        raise ConfigError(f"{name} must be True or False.")


def _positive_int(name: str, value: int) -> None:
    if not isinstance(value, int) or value <= 0:
        raise ConfigError(f"{name} must be a positive integer.")


def _non_negative(name: str, value: float) -> None:
    if value < 0:
        raise ConfigError(f"{name} must be non-negative.")


def _opacity(name: str, value: float) -> None:
    if not 0.0 <= value <= 1.0:
        raise ConfigError(f"{name} must be between 0.0 and 1.0.")


def _non_empty_string(name: str, value: str) -> None:
    if not isinstance(value, str) or not value.strip():
        raise ConfigError(f"{name} must be a non-empty string.")


def _validate_pattern(name: str, pattern: str) -> None:
    try:
        pattern.format(index=1, slug="sample")
    except Exception as exc:
        raise ConfigError(f"{name} must support {{index}} and {{slug}} formatting: {exc}") from exc
