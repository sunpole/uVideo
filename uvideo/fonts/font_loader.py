from __future__ import annotations

import logging
from pathlib import Path

from PIL import ImageFont

from uvideo.config import DEBUG_LABEL_FONT_SIZE, TEXT_FONT_CUSTOM_PATH, TEXT_FONT_NAME, TEXT_FONT_SIZE
from uvideo.constants import FONT_PATHS
from uvideo.exceptions import AssetNotFoundError

logger = logging.getLogger(__name__)


def get_font_path() -> Path:
    """Return the configured project font path."""
    if TEXT_FONT_CUSTOM_PATH:
        font_path = Path(TEXT_FONT_CUSTOM_PATH)
        if font_path.exists():
            logger.info("Using custom font: %s", font_path)
            return font_path
        raise AssetNotFoundError(f"Custom font not found: {font_path}")

    font_path = FONT_PATHS.get(TEXT_FONT_NAME.lower())
    if font_path and font_path.exists():
        logger.info("Using font '%s': %s", TEXT_FONT_NAME, font_path)
        return font_path

    raise AssetNotFoundError(
        "Font not found. Set TEXT_FONT_NAME to arial/calibri/tahoma or TEXT_FONT_CUSTOM_PATH."
    )


def get_text_font() -> ImageFont.FreeTypeFont:
    """Load the main text font with the configured size."""
    return ImageFont.truetype(str(get_font_path()), TEXT_FONT_SIZE)


def get_label_font() -> ImageFont.FreeTypeFont:
    """Load the debug label font with the configured size."""
    return ImageFont.truetype(str(get_font_path()), DEBUG_LABEL_FONT_SIZE)
