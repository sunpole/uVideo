from __future__ import annotations

import logging
from pathlib import Path

from uvideo.constants import TEXT_ENCODING
from uvideo.exceptions import AssetNotFoundError, ConfigError
from uvideo.paths import text_path

logger = logging.getLogger(__name__)


def load_text_file(path: Path, allow_empty: bool = False) -> str:
    """Load a UTF-8 text file."""
    if not path.exists():
        raise AssetNotFoundError(f"Text file not found: {path}")

    text = path.read_text(encoding=TEXT_ENCODING).strip()
    if not text and not allow_empty:
        raise ConfigError(f"Text file is empty: {path}")

    logger.info("Loaded text file: %s", path)
    return text


def load_project_text() -> str:
    """Load the primary project text from input/texts/001.txt."""
    return load_text_file(text_path())
