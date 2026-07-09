from __future__ import annotations

import json
from datetime import datetime, timezone

from uvideo import config
from uvideo.io.file_utils import ensure_directory
from uvideo.paths import history_path
from uvideo.queue.render_job import RenderJob


def write_history_entry(job: RenderJob, mode: str) -> None:
    """Append one render result to history/render_history.jsonl."""
    if not config.HISTORY_ENABLED:
        return

    path = history_path()
    ensure_directory(path.parent)

    entry = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "project_version": config.PROJECT_VERSION,
        "mode": mode,
        "text_file": str(job.text_path),
        "output_video": str(job.output_video_path),
        "output_preview": str(job.output_preview_path),
        "text_mode": config.TEXT_MODE,
        "render_mode": config.RENDER_MODE,
        "template_name": job.template_name,
        "duration": job.duration,
        "fps": config.FPS,
        "codec": config.VIDEO_CODEC,
        "bitrate": config.VIDEO_BITRATE,
        "success": job.status == "success",
        "error": job.error_message,
        "render_time_seconds": job.render_time,
    }

    with path.open("a", encoding="utf-8") as file:
        file.write(json.dumps(entry, ensure_ascii=False) + "\n")
