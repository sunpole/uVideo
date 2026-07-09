from __future__ import annotations

import logging
from pathlib import Path

from uvideo import config
from uvideo.io.file_utils import ensure_directory
from uvideo.render.text_data import TextData

logger = logging.getLogger(__name__)


def write_srt(path: Path, text: str, text_data: TextData, duration: float) -> None:
    """Write a simple SRT subtitle file next to a rendered video."""
    if not config.SUBTITLES_ENABLED:
        return

    ensure_directory(path.parent)
    blocks = _build_blocks(text, text_data, duration)
    path.write_text("\n\n".join(blocks) + "\n", encoding="utf-8")
    logger.info("Saved SRT subtitles: %s", path)


def _build_blocks(text: str, text_data: TextData, duration: float) -> list[str]:
    if config.SUBTITLES_MODE == "full":
        return [_block(1, 0.0, duration, text)]

    if config.SUBTITLES_MODE == "lines":
        lines = [line for line in text_data["lines"] if line.strip()]
        if not lines:
            return [_block(1, 0.0, duration, text)]

        step = duration / len(lines)
        return [
            _block(index, step * (index - 1), min(duration, step * index), line)
            for index, line in enumerate(lines, start=1)
        ]

    pages = text_data["pages"] or [[text]]
    blocks = []
    for index, page in enumerate(pages, start=1):
        start = min(duration, config.PAGE_SECONDS * (index - 1))
        end = min(duration, config.PAGE_SECONDS * index)
        if end <= start:
            end = duration
        blocks.append(_block(index, start, end, "\n".join(page)))
    return blocks


def _block(index: int, start: float, end: float, text: str) -> str:
    return f"{index}\n{_timestamp(start)} --> {_timestamp(end)}\n{text.strip()}"


def _timestamp(seconds: float) -> str:
    seconds = max(0.0, seconds)
    millis = int(round(seconds * 1000))
    hours, remainder = divmod(millis, 3_600_000)
    minutes, remainder = divmod(remainder, 60_000)
    secs, millis = divmod(remainder, 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
