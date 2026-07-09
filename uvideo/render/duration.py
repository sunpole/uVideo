from __future__ import annotations

from uvideo import config
from uvideo.graphics.draw_utils import clamp
from uvideo.render.text_data import TextData


def calculate_duration(text: str, text_data: TextData) -> float:
    """Calculate final video duration based on the configured text mode."""
    if not config.AUTO_DURATION:
        return config.DURATION

    if config.TEXT_MODE == "scroll":
        distance = (
            config.TEXT_BOX_H
            + config.SCROLL_START_OFFSET
            + text_data["total_text_height"]
            + config.SCROLL_END_OFFSET
        )
        duration = distance / config.SCROLL_SPEED_PX_PER_SECOND
        return clamp(duration, config.MIN_DURATION, config.MAX_DURATION)

    if config.TEXT_MODE == "pages":
        page_count = max(1, len(text_data["pages"]))
        duration = page_count * config.PAGE_SECONDS
        return clamp(duration, config.MIN_DURATION, config.MAX_DURATION)

    if config.TEXT_MODE == "typewriter":
        duration = len(text) / config.TYPEWRITER_CHARS_PER_SECOND
        duration += config.TYPEWRITER_HOLD_AFTER_FINISH
        return clamp(duration, config.MIN_DURATION, config.MAX_DURATION)

    return clamp(config.DURATION, config.MIN_DURATION, config.MAX_DURATION)
