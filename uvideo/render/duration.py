from __future__ import annotations

from uvideo.config import (
    AUTO_DURATION,
    DURATION,
    MAX_DURATION,
    MIN_DURATION,
    PAGE_SECONDS,
    SCROLL_END_OFFSET,
    SCROLL_SPEED_PX_PER_SECOND,
    SCROLL_START_OFFSET,
    TEXT_BOX_H,
    TEXT_MODE,
    TYPEWRITER_CHARS_PER_SECOND,
    TYPEWRITER_HOLD_AFTER_FINISH,
)
from uvideo.graphics.draw_utils import clamp
from uvideo.render.text_data import TextData


def calculate_duration(text: str, text_data: TextData) -> float:
    """Calculate final video duration based on the configured text mode."""
    if not AUTO_DURATION:
        return DURATION

    if TEXT_MODE == "scroll":
        distance = (
            TEXT_BOX_H
            + SCROLL_START_OFFSET
            + text_data["total_text_height"]
            + SCROLL_END_OFFSET
        )
        duration = distance / SCROLL_SPEED_PX_PER_SECOND
        return clamp(duration, MIN_DURATION, MAX_DURATION)

    if TEXT_MODE == "pages":
        page_count = max(1, len(text_data["pages"]))
        duration = page_count * PAGE_SECONDS
        return clamp(duration, MIN_DURATION, MAX_DURATION)

    if TEXT_MODE == "typewriter":
        duration = len(text) / TYPEWRITER_CHARS_PER_SECOND
        duration += TYPEWRITER_HOLD_AFTER_FINISH
        return clamp(duration, MIN_DURATION, MAX_DURATION)

    return clamp(DURATION, MIN_DURATION, MAX_DURATION)
