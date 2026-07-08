from __future__ import annotations

import logging
import time
from collections.abc import Callable

from moviepy import VideoClip
from PIL import Image

from uvideo.audio.audio_loader import apply_audio_if_enabled
from uvideo.config import (
    DEBUG_MODE,
    FPS,
    PREVIEW_SECOND,
    PROJECT_VERSION,
    RENDER_MODE,
    TEXT_MODE,
    TEXT_TRANSFORM,
    USE_AUDIO,
    VIDEO_BITRATE,
    VIDEO_CODEC,
)
from uvideo.config_validation import validate_config
from uvideo.fonts.font_loader import get_label_font, get_text_font
from uvideo.io.file_utils import ensure_directory
from uvideo.io.text_loader import load_project_text
from uvideo.paths import OUTPUT_DIR, OUTPUT_IMAGE_PATH, OUTPUT_VIDEO_PATH, RENDER_LOG_PATH
from uvideo.render.duration import calculate_duration
from uvideo.render.frame_renderer import build_frame_renderer
from uvideo.render.text_data import prepare_text_data
from uvideo.text_modes.text_transform import apply_text_transform

logger = logging.getLogger(__name__)


def render_video() -> None:
    """Render preview PNG and/or MP4 video using the configured project input."""
    start_time = time.perf_counter()
    validate_config()

    ensure_directory(OUTPUT_DIR)

    text = apply_text_transform(load_project_text())

    text_font = get_text_font()
    label_font = get_label_font()

    text_data = prepare_text_data(text, text_font)
    duration = calculate_duration(text, text_data)

    _print_start_summary(duration)
    logger.info(
        "Starting render: version=%s render_mode=%s text_mode=%s transform=%s duration=%.2f fps=%s",
        PROJECT_VERSION,
        RENDER_MODE,
        TEXT_MODE,
        TEXT_TRANSFORM,
        duration,
        FPS,
    )

    make_frame = build_frame_renderer(
        text=text,
        duration=duration,
        text_font=text_font,
        label_font=label_font,
        text_data=text_data,
    )
    cleanup = getattr(make_frame, "_uvideo_cleanup", _noop)

    try:
        if RENDER_MODE in {"preview", "both"}:
            _render_preview(make_frame, duration)

        if RENDER_MODE in {"video", "both"}:
            _render_mp4(make_frame, duration)
    finally:
        cleanup()

    render_time = time.perf_counter() - start_time

    logger.info("Render complete: mode=%s render_time=%.2f sec", RENDER_MODE, render_time)
    _print_finish_summary(render_time)


def _render_preview(make_frame: Callable[[float], object], duration: float) -> None:
    preview_time = _clamp_preview_time(duration)
    frame = Image.fromarray(make_frame(preview_time))
    frame.save(OUTPUT_IMAGE_PATH, quality=95)
    logger.info("Saved PNG preview: %s at %.2f sec", OUTPUT_IMAGE_PATH, preview_time)


def _render_mp4(make_frame: Callable[[float], object], duration: float) -> None:
    clip = VideoClip(
        frame_function=make_frame,
        duration=duration,
    )
    try:
        clip = apply_audio_if_enabled(clip, duration)

        clip.write_videofile(
            str(OUTPUT_VIDEO_PATH),
            fps=FPS,
            codec=VIDEO_CODEC,
            bitrate=VIDEO_BITRATE,
            audio=USE_AUDIO,
        )
    finally:
        clip.close()

    logger.info("Saved MP4 video: %s", OUTPUT_VIDEO_PATH)


def _clamp_preview_time(duration: float) -> float:
    if duration <= 0:
        return 0.0

    max_time = max(0.0, duration - (1 / FPS))
    return max(0.0, min(PREVIEW_SECOND, max_time))


def _print_start_summary(duration: float) -> None:
    print("uVideo / Video Factory")
    print("=" * 60)
    print(f"Version: {PROJECT_VERSION}")
    print(f"RENDER_MODE: {RENDER_MODE}")
    print(f"TEXT_MODE: {TEXT_MODE}")
    print(f"TEXT_TRANSFORM: {TEXT_TRANSFORM}")
    print(f"DEBUG_MODE: {DEBUG_MODE}")
    print(f"Duration: {duration:.2f} sec")
    print(f"FPS: {FPS}")
    print(f"Codec: {VIDEO_CODEC}")
    print(f"Bitrate: {VIDEO_BITRATE}")
    if RENDER_MODE in {"preview", "both"}:
        print(f"Preview second: {_clamp_preview_time(duration):.2f}")
        print(f"Preview: {OUTPUT_IMAGE_PATH}")
    if RENDER_MODE in {"video", "both"}:
        print(f"Output: {OUTPUT_VIDEO_PATH}")
    print("=" * 60)


def _print_finish_summary(render_time: float) -> None:
    print()
    print("DONE")
    print("=" * 60)
    if RENDER_MODE in {"preview", "both"}:
        print(f"PNG preview: {OUTPUT_IMAGE_PATH}")
    if RENDER_MODE in {"video", "both"}:
        print(f"MP4 video:   {OUTPUT_VIDEO_PATH}")
    print(f"Log file:    {RENDER_LOG_PATH}")
    print(f"Render time: {render_time:.2f} sec")
    print("=" * 60)


def _noop() -> None:
    return None
