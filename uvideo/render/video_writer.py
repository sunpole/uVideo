from __future__ import annotations

import logging
from collections.abc import Callable

from moviepy import VideoClip
from PIL import Image

from uvideo import config
from uvideo.audio.audio_loader import apply_audio
from uvideo.config_validation import validate_config
from uvideo.fonts.font_loader import get_label_font, get_text_font
from uvideo.io.file_utils import ensure_directory
from uvideo.paths import OUTPUT_DIR, RENDER_LOG_PATH
from uvideo.queue.job_builder import build_batch_jobs, build_single_job
from uvideo.queue.job_runner import run_jobs
from uvideo.queue.render_job import RenderJob
from uvideo.render.duration import calculate_duration
from uvideo.render.frame_renderer import build_frame_renderer
from uvideo.render.text_data import prepare_text_data
from uvideo.subtitles.srt_writer import write_srt
from uvideo.templates.template_loader import apply_template_if_enabled
from uvideo.text_modes.text_transform import apply_text_transform

logger = logging.getLogger(__name__)


def render_video() -> None:
    """Render one configured video or a sequential batch queue."""
    template_name = apply_template_if_enabled()
    validate_config()
    ensure_directory(OUTPUT_DIR)

    if config.BATCH_MODE:
        jobs = build_batch_jobs(template_name)
        _print_batch_start(jobs)
        summary = run_jobs(jobs, _render_job, mode="batch")
        _print_batch_finish(summary)
        return

    job = build_single_job(template_name)
    _print_single_start(job)
    summary = run_jobs([job], _render_job, mode="single")
    _print_single_finish(job, summary)


def _render_job(job: RenderJob) -> None:
    if not job.text:
        raise ValueError(f"Text file is empty: {job.text_path}")

    text = apply_text_transform(job.text)
    text_font = get_text_font()
    label_font = get_label_font()

    text_data = prepare_text_data(text, text_font)
    duration = calculate_duration(text, text_data)
    job.duration = duration

    logger.info(
        "Rendering job: index=%s text=%s version=%s render_mode=%s text_mode=%s transform=%s duration=%.2f fps=%s",
        job.index,
        job.text_path,
        config.PROJECT_VERSION,
        config.RENDER_MODE,
        config.TEXT_MODE,
        config.TEXT_TRANSFORM,
        duration,
        config.FPS,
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
        if _should_render_preview():
            _render_preview(make_frame, duration, job.output_preview_path)

        if config.RENDER_MODE in {"video", "both"}:
            _render_mp4(make_frame, duration, job.output_video_path)

        if config.SUBTITLES_ENABLED and job.output_subtitle_path is not None:
            write_srt(job.output_subtitle_path, text, text_data, duration)
    finally:
        cleanup()


def _should_render_preview() -> bool:
    return config.RENDER_MODE in {"preview", "both"} or (
        config.BATCH_MODE and config.BATCH_SAVE_INDIVIDUAL_PREVIEWS
    )


def _render_preview(make_frame: Callable[[float], object], duration: float, output_path) -> None:
    preview_time = _clamp_preview_time(duration)
    ensure_directory(output_path.parent)
    frame = Image.fromarray(make_frame(preview_time))
    frame.save(output_path, quality=95)
    logger.info("Saved PNG preview: %s at %.2f sec", output_path, preview_time)


def _render_mp4(make_frame: Callable[[float], object], duration: float, output_path) -> None:
    ensure_directory(output_path.parent)
    clip = VideoClip(frame_function=make_frame, duration=duration)
    try:
        clip = apply_audio(clip, duration)

        clip.write_videofile(
            str(output_path),
            fps=config.FPS,
            codec=config.VIDEO_CODEC,
            bitrate=config.VIDEO_BITRATE,
            audio=getattr(clip, "audio", None) is not None,
        )
    finally:
        _close_audio_source_clips(clip)
        clip.close()

    logger.info("Saved MP4 video: %s", output_path)


def _close_audio_source_clips(clip) -> None:
    for source_clip in getattr(clip, "_uvideo_audio_source_clips", []):
        try:
            source_clip.close()
        except Exception as exc:
            logger.warning("Could not close audio source clip: %s", exc)


def _clamp_preview_time(duration: float) -> float:
    if duration <= 0:
        return 0.0

    max_time = max(0.0, duration - (1 / config.FPS))
    return max(0.0, min(config.PREVIEW_SECOND, max_time))


def _print_single_start(job: RenderJob) -> None:
    print("uVideo / Video Factory")
    print("=" * 60)
    print(f"Version: {config.PROJECT_VERSION}")
    print("Mode: single")
    print(f"RENDER_MODE: {config.RENDER_MODE}")
    print(f"TEXT_MODE: {config.TEXT_MODE}")
    print(f"TEXT_TRANSFORM: {config.TEXT_TRANSFORM}")
    print(f"DEBUG_MODE: {config.DEBUG_MODE}")
    print(f"Template: {job.template_name or 'none'}")
    print(f"Input: {job.text_path}")
    print(f"FPS: {config.FPS}")
    print(f"Codec: {config.VIDEO_CODEC}")
    print(f"Bitrate: {config.VIDEO_BITRATE}")
    print(f"Output: {job.output_video_path}")
    print("=" * 60)


def _print_single_finish(job: RenderJob, summary: dict[str, float | int]) -> None:
    print()
    print("DONE")
    print("=" * 60)
    if _should_render_preview():
        print(f"PNG preview: {job.output_preview_path}")
    if config.RENDER_MODE in {"video", "both"}:
        print(f"MP4 video:   {job.output_video_path}")
    if config.SUBTITLES_ENABLED and job.output_subtitle_path is not None:
        print(f"Subtitles:   {job.output_subtitle_path}")
    print(f"Log file:    {RENDER_LOG_PATH}")
    print(f"Render time: {summary['render_time']:.2f} sec")
    print("=" * 60)


def _print_batch_start(jobs: list[RenderJob]) -> None:
    print("uVideo / Video Factory")
    print("=" * 60)
    print(f"Version: {config.PROJECT_VERSION}")
    print("Mode: batch")
    print(f"Jobs: {len(jobs)}")
    print(f"RENDER_MODE: {config.RENDER_MODE}")
    print(f"TEXT_MODE: {config.TEXT_MODE}")
    print(f"Template: {config.TEMPLATE_NAME if config.USE_TEMPLATE else 'none'}")
    print(f"Codec: {config.VIDEO_CODEC}")
    print("=" * 60)


def _print_batch_finish(summary: dict[str, float | int]) -> None:
    print()
    print("BATCH DONE")
    print("=" * 60)
    print(f"Total files: {summary['total']}")
    print(f"Success:     {summary['success']}")
    print(f"Skipped:     {summary['skipped']}")
    print(f"Errors:      {summary['errors']}")
    print(f"Log file:    {RENDER_LOG_PATH}")
    print(f"Render time: {summary['render_time']:.2f} sec")
    print("=" * 60)


def _noop() -> None:
    return None
