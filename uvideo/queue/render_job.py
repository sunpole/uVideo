from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass
class RenderJob:
    index: int
    text_path: Path
    text: str
    output_video_path: Path
    output_preview_path: Path
    template_name: str | None
    status: str = "pending"
    error_message: str = ""
    duration: float = 0.0
    render_time: float = 0.0
    output_subtitle_path: Path | None = None
