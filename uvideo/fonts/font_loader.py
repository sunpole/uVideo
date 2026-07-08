from __future__ import annotations

import logging
from pathlib import Path

from PIL import ImageFont

from uvideo.config import DEBUG_LABEL_FONT_SIZE, TEXT_FONT_SIZE
from uvideo.constants import FONT_PATHS
from uvideo.exceptions import AssetNotFoundError

logger = logging.getLogger(__name__)


def get_font_path() -> Path:
    """Return the first available Windows font supported by the project."""
    for font_path in FONT_PATHS:
        if font_path.exists():
            logger.info("Using font: %s", font_path)
            return font_path

    raise AssetNotFoundError(
        "Не найден шрифт Arial/Calibri/Tahoma в C:/Windows/Fonts"
    )


def get_text_font() -> ImageFont.FreeTypeFont:
    """Load the main text font with the configured size."""
    return ImageFont.truetype(str(get_font_path()), TEXT_FONT_SIZE)


def get_label_font() -> ImageFont.FreeTypeFont:
    """Load the debug label font with the configured size."""
    return ImageFont.truetype(str(get_font_path()), DEBUG_LABEL_FONT_SIZE)
