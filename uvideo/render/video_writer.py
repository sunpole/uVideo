from __future__ import annotations

import logging
import time

from moviepy import VideoClip
from PIL import Image

from uvideo.audio.audio_loader import apply_audio_if_enabled
from uvideo.config import DEBUG_MODE, FPS, TEXT_MODE, USE_AUDIO, VIDEO_BITRATE, VIDEO_CODEC
from uvideo.fonts.font_loader import get_label_font, get_text_font
from uvideo.io.file_utils import ensure_directory
from uvideo.io.text_loader import load_project_text
from uvideo.paths import OUTPUT_DIR, OUTPUT_IMAGE_PATH, OUTPUT_VIDEO_PATH, RENDER_LOG_PATH
from uvideo.render.duration import calculate_duration
from uvideo.render.frame_renderer import build_frame_renderer
from uvideo.render.text_data import prepare_text_data

logger = logging.getLogger(__name__)


def render_video() -> None:
    """Render preview PNG and MP4 video using the configured project input."""
    start_time = time.perf_counter()

    ensure_directory(OUTPUT_DIR)

    text = load_project_text()

    text_font = get_text_font()
    label_font = get_label_font()

    text_data = prepare_text_data(text, text_font)
    duration = calculate_duration(text, text_data)

    _print_start_summary(duration)
    logger.info("Starting render: mode=%s duration=%.2f fps=%s", TEXT_MODE, duration, FPS)

    make_frame = build_frame_renderer(
        text=text,
        duration=duration,
        text_font=text_font,
        label_font=label_font,
        text_data=text_data,
    )

    first_frame = Image.fromarray(make_frame(0))
    first_frame.save(OUTPUT_IMAGE_PATH, quality=95)
    logger.info("Saved PNG preview: %s", OUTPUT_IMAGE_PATH)

    clip = VideoClip(
        frame_function=make_frame,
        duration=duration,
    )
    clip = apply_audio_if_enabled(clip, duration)

    clip.write_videofile(
        str(OUTPUT_VIDEO_PATH),
        fps=FPS,
        codec=VIDEO_CODEC,
        bitrate=VIDEO_BITRATE,
        audio=USE_AUDIO,
    )

    end_time = time.perf_counter()
    render_time = end_time - start_time

    logger.info("Render complete: %s", OUTPUT_VIDEO_PATH)
    _print_finish_summary(render_time)


def _print_start_summary(duration: float) -> None:
    print("uVideo / Video Factory")
    print("=" * 60)
    print(f"TEXT_MODE: {TEXT_MODE}")
    print(f"DEBUG_MODE: {DEBUG_MODE}")
    print(f"Duration: {duration:.2f} sec")
    print(f"FPS: {FPS}")
    print(f"Codec: {VIDEO_CODEC}")
    print(f"Bitrate: {VIDEO_BITRATE}")
    print(f"Output: {OUTPUT_VIDEO_PATH}")
    print("=" * 60)


def _print_finish_summary(render_time: float) -> None:
    print()
    print("ГОТОВО")
    print("=" * 60)
    print(f"PNG preview: {OUTPUT_IMAGE_PATH}")
    print(f"MP4 video:   {OUTPUT_VIDEO_PATH}")
    print(f"Log file:    {RENDER_LOG_PATH}")
    print(f"Render time: {render_time:.2f} sec")
    print("=" * 60)
