from __future__ import annotations

import logging
import time
from collections.abc import Callable

from uvideo import config
from uvideo.history.history_writer import write_history_entry
from uvideo.queue.render_job import RenderJob

logger = logging.getLogger(__name__)

RenderJobFn = Callable[[RenderJob], None]


def run_jobs(jobs: list[RenderJob], render_job: RenderJobFn, mode: str) -> dict[str, float | int]:
    """Run a sequential render queue and record per-job status."""
    start_time = time.perf_counter()
    summary = {"total": len(jobs), "success": 0, "skipped": 0, "errors": 0, "render_time": 0.0}

    logger.info("Starting %s render queue: jobs=%s", mode, len(jobs))

    for job in jobs:
        if job.status == "skipped":
            summary["skipped"] += 1
            logger.info("Job skipped: index=%s text=%s reason=%s", job.index, job.text_path, job.error_message)
            write_history_entry(job, mode)
            continue

        job.status = "running"
        job_start = time.perf_counter()
        logger.info(
            "Job started: index=%s text=%s template=%s output=%s preview=%s subtitles=%s",
            job.index,
            job.text_path,
            job.template_name or "none",
            job.output_video_path,
            job.output_preview_path,
            job.output_subtitle_path,
        )

        try:
            render_job(job)
            job.status = "success"
            summary["success"] += 1
        except Exception as exc:
            job.status = "error"
            job.error_message = str(exc)
            summary["errors"] += 1
            logger.exception("Job failed: index=%s text=%s", job.index, job.text_path)
            if not config.BATCH_CONTINUE_ON_ERROR:
                write_history_entry(job, mode)
                raise
        finally:
            job.render_time = time.perf_counter() - job_start
            logger.info(
                "Job finished: index=%s status=%s duration=%.2f render_time=%.2f",
                job.index,
                job.status,
                job.duration,
                job.render_time,
            )
            write_history_entry(job, mode)

    summary["render_time"] = time.perf_counter() - start_time
    logger.info(
        "Render queue complete: total=%s success=%s skipped=%s errors=%s render_time=%.2f",
        summary["total"],
        summary["success"],
        summary["skipped"],
        summary["errors"],
        summary["render_time"],
    )
    return summary
