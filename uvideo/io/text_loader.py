from __future__ import annotations

import logging

from uvideo.constants import TEXT_ENCODING
from uvideo.exceptions import AssetNotFoundError, ConfigError
from uvideo.paths import TEXT_PATH

logger = logging.getLogger(__name__)


def load_project_text() -> str:
    """Load the primary project text from input/texts/001.txt."""
    if not TEXT_PATH.exists():
        raise AssetNotFoundError(f"Не найден файл текста: {TEXT_PATH}")

    text = TEXT_PATH.read_text(encoding=TEXT_ENCODING).strip()

    if not text:
        raise ConfigError("Файл input/texts/001.txt пустой.")

    logger.info("Loaded text file: %s", TEXT_PATH)
    return text
