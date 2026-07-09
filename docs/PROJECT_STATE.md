# uVideo Project State

## Current State

The current development branch is `feature/batch-templates-history-audio`,
created from `main` after the `v0.5.0` release. This branch prepares v0.6.0:
Batch Render, Templates, Queue, History, Audio Control.

`main` contains `v0.5.0 Central Config, Layers, Preview`.

## Architecture

- `app.py` remains a short CLI entrypoint.
- `uvideo/config.py` remains the main user settings surface.
- Rendering lives under `uvideo/render/`.
- Batch jobs are sequential and live under `uvideo/queue/`.
- Templates, history, subtitles, and audio routing are separate small modules.
- Runtime config values are read dynamically so template overlays affect the
  active render without restarting Python.

## Defaults

Default behavior remains single-video rendering:

- `BATCH_MODE = False`
- `USE_TEMPLATE = False`
- `SUBTITLES_ENABLED = False`
- `BACKGROUND_VIDEO_AUDIO_MODE = "mute"`
- `TEXT_MODE = "scroll"`
- `DEBUG_MODE = True`
- `VIDEO_CODEC = "libx264"`
- `FPS = 24`

## Outputs

- Single video: `output/uvideo_text_modes.mp4`.
- Batch videos: `output/video_{index:03d}_{slug}.mp4`.
- Preview PNGs: `output/preview_frame.png` or `output/preview_{index:03d}_{slug}.png`.
- SRT files: `output/subtitles_{index:03d}_{slug}.srt`.
- History: `history/render_history.jsonl`.
- Logs: `logs/render.log`.

## Limits

v0.6.0 does not include GUI, EXE packaging, Android export, async rendering,
autopublishing, burned-in subtitles, ASS subtitles, speech recognition, or
automatic voice timing.

## Git Hygiene

Runtime outputs, logs, history, caches, virtual environment files, release
archives, and local task documents are excluded from public commits.
