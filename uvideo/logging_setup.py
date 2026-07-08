"""Logging configuration for console and rotating render log output."""

from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler

from uvideo.config import LOG_BACKUP_COUNT, LOG_MAX_BYTES
from uvideo.paths import LOGS_DIR, RENDER_LOG_PATH


def setup_logging(level: int = logging.INFO) -> None:
    """Configure root logging once for console and logs/render.log."""
    LOGS_DIR.mkdir(parents=True, exist_ok=True)

    root_logger = logging.getLogger()
    root_logger.setLevel(level)

    if getattr(root_logger, "_uvideo_logging_configured", False):
        return

    formatter = logging.Formatter(
        "%(asctime)s | %(levelname)s | %(name)s | %(message)s"
    )

    console_handler = logging.StreamHandler()
    console_handler.setLevel(level)
    console_handler.setFormatter(formatter)

    file_handler = RotatingFileHandler(
        RENDER_LOG_PATH,
        maxBytes=LOG_MAX_BYTES,
        backupCount=LOG_BACKUP_COUNT,
        encoding="utf-8",
    )
    file_handler.setLevel(level)
    file_handler.setFormatter(formatter)

    root_logger.addHandler(console_handler)
    root_logger.addHandler(file_handler)
    setattr(root_logger, "_uvideo_logging_configured", True)
