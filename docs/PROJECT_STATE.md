# uVideo / Video Factory - Project State

Captured: 2026-07-08

## Status

uVideo is a local Python text-to-video renderer. The current development branch
is `feature/central-config-layers-preview`, created from `main` after the
`v0.4.0` modular baseline release.

This branch prepares v0.5.0. It is not merged into `main`.
v0.5.0 remains a local single-project renderer; batch rendering, GUI, EXE
packaging, and Android export are outside this PR.

## Version Baselines

- `v0.3.0` - preserved monolithic baseline.
- `v0.4.0` - modular baseline merged to `main` and released.
- `0.5.0-dev` - central config, validation, layers, preview mode, and fade
  settings on the feature branch.

## Runtime Environment

- Python: 3.13.14
- MoviePy: 2.2.1 in `requirements.txt`
- NumPy: 2.2.6
- Pillow: 11.3.0
- python-dotenv: 1.2.2
- FFmpeg: used through MoviePy
- Default codec: `libx264`
- NVENC: intentionally unused by the production renderer

## Architecture

- `app.py` remains the CLI entry point and calls `render_video()`.
- `uvideo/config.py` is the central user-editable settings file.
- `uvideo/config_validation.py` validates config before rendering.
- `uvideo/paths.py` derives all project paths from config names.
- `uvideo/render/video_writer.py` orchestrates text loading, transform, font
  loading, duration, preview/video output, audio, logging, and summary.
- `uvideo/render/frame_renderer.py` composes frames from background, middle
  layer, debug overlays, text layer, and fade effects.

## Default Outputs

With `RENDER_MODE = "video"`:

- `output/uvideo_text_modes.mp4`
- `logs/render.log`

With `RENDER_MODE = "preview"` or `"both"`:

- `output/preview_frame.png`

## v0.5.0 Additions

- `PROJECT_VERSION = "0.5.0"`.
- `RENDER_MODE`: `video`, `preview`, `both`.
- `PREVIEW_SECOND` and `PREVIEW_OUTPUT_NAME`.
- `TEXT_TRANSFORM`: `none`, `upper`, `lower`, `title`, `sentence`.
- `TEXT_HORIZONTAL_ALIGN`: `left`, `center`, `right`, `justify`.
- `TEXT_VERTICAL_ALIGN`: `top`, `center`, `bottom`.
- `TEXT_OPACITY`, `TEXT_STROKE_ENABLED`, `TEXT_STROKE_OPACITY`.
- `BACKGROUND_LAYER_MODE`: `color`, `image`, `video`.
- Solid middle overlay layer between background and text, disabled by default
  to preserve baseline pixels.
- Safe video fade through frame darkening.
- Text fade through opacity multiplier.
- Audio loop and fade through MoviePy v2 audio effects when available.

## Git Hygiene

The public repository excludes runtime outputs, logs, caches, virtual
environment files, release archives, and local task documents such as
`docs/04_CODEX_WORK.md`, `docs/05_CODEX_WORK.md`, and `docs/06_CODEX_WORK.md`.
