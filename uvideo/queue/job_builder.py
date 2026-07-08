from __future__ import annotations

import re
from pathlib import Path

from uvideo import config
from uvideo.constants import TEXT_ENCODING
from uvideo.paths import batch_texts_dir, output_image_path, output_video_path, text_path
from uvideo.queue.render_job import RenderJob


def build_single_job(template_name: str | None = None) -> RenderJob:
    source_path = text_path()
    slug = _slugify(source_path.stem)
    return RenderJob(
        index=1,
        text_path=source_path,
        text=source_path.read_text(encoding=TEXT_ENCODING).strip(),
        output_video_path=output_video_path(),
        output_preview_path=output_image_path(),
        output_subtitle_path=_subtitle_path(1, slug),
        template_name=template_name,
    )


def build_batch_jobs(template_name: str | None = None) -> list[RenderJob]:
    input_dir = batch_texts_dir()
    jobs: list[RenderJob] = []

    for index, text_path in enumerate(sorted(input_dir.glob("*.txt")), start=1):
        text = text_path.read_text(encoding=TEXT_ENCODING).strip()
        slug = _slugify(text_path.stem)
        job = RenderJob(
            index=index,
            text_path=text_path,
            text=text,
            output_video_path=_pattern_path(config.BATCH_OUTPUT_NAME_PATTERN, index, slug),
            output_preview_path=_pattern_path(config.BATCH_PREVIEW_NAME_PATTERN, index, slug),
            output_subtitle_path=_subtitle_path(index, slug),
            template_name=template_name,
        )

        if not text and config.BATCH_SKIP_EMPTY_TEXTS:
            job.status = "skipped"
            job.error_message = "empty text"

        jobs.append(job)

    return jobs


def _pattern_path(pattern: str, index: int, slug: str) -> Path:
    return output_video_path().parent / pattern.format(index=index, slug=slug)


def _subtitle_path(index: int, slug: str) -> Path:
    return output_video_path().parent / config.SUBTITLES_OUTPUT_NAME_PATTERN.format(
        index=index,
        slug=slug,
    )


def _slugify(value: str) -> str:
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", value.lower()).strip("-")
    return slug or "text"
