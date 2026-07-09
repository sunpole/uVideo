from __future__ import annotations

import json
import logging
from typing import Any

from uvideo import config
from uvideo.paths import template_path

logger = logging.getLogger(__name__)

_UNSAFE_TEMPLATE_KEYS = {
    "PROJECT_VERSION",
    "TEXT_INPUT_NAME",
    "OUTPUT_VIDEO_NAME",
    "PREVIEW_OUTPUT_NAME",
    "BATCH_INPUT_DIR_NAME",
    "BATCH_OUTPUT_NAME_PATTERN",
    "BATCH_PREVIEW_NAME_PATTERN",
    "TEMPLATE_NAME",
    "TEMPLATES_DIR_NAME",
    "HISTORY_DIR_NAME",
    "HISTORY_FILE_NAME",
    "AUDIO_FILE_NAME",
    "BACKGROUND_IMAGE_NAME",
    "BACKGROUND_VIDEO_NAME",
    "SUBTITLES_OUTPUT_NAME_PATTERN",
    "LOG_FILE_NAME",
    "TEXT_FONT_CUSTOM_PATH",
}


def apply_template_if_enabled() -> str | None:
    """Apply the configured JSON template over config.py values."""
    if not config.USE_TEMPLATE:
        return None

    path = template_path()
    values = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(values, dict):
        raise ValueError(f"Template must be a JSON object: {path}")

    applied = 0
    for key, value in values.items():
        if key in _UNSAFE_TEMPLATE_KEYS or not _is_known_config_key(key):
            logger.warning("Ignoring unsupported template key '%s' in %s", key, path)
            continue

        setattr(config, key, _normalize_value(key, value))
        applied += 1

    logger.info("Applied template '%s' from %s (%s keys)", config.TEMPLATE_NAME, path, applied)
    return config.TEMPLATE_NAME


def _is_known_config_key(key: str) -> bool:
    return key.isupper() and hasattr(config, key)


def _normalize_value(key: str, value: Any) -> Any:
    if key.endswith("COLOR") and isinstance(value, list):
        return tuple(value)
    return value
