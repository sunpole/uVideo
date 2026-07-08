# uVideo File Map

## Root

- `.gitignore` - excludes the virtual environment, runtime output, logs,
  Python caches, release archives, and temp/editor files.
- `LICENSE.md` - proprietary/source-available license.
- `README.md` - project overview, setup, run command, outputs, and defaults.
- `requirements.txt` - pinned Python dependencies.
- `app.py` - short CLI entry point; sets up logging and calls `render_video()`.
- `app_v0_3_monolith_backup.py` - preserved v0.3.0 monolith backup.
- `benchmark_encode.py` - standalone CPU/GPU encoding benchmark; not part of the
  production renderer.

## Package `uvideo/`

- `uvideo/__init__.py` - package metadata.
- `uvideo/config.py` - central user-editable configuration for v0.5.0.
- `uvideo/config_validation.py` - validates modes, dimensions, opacity, assets,
  codec, bitrate, and timing settings before rendering.
- `uvideo/constants.py` - supported modes, text transforms, alignments, and font
  candidates.
- `uvideo/paths.py` - central project paths derived from config names.
- `uvideo/logging_setup.py` - console logging and rotating `logs/render.log`.
- `uvideo/exceptions.py` - project-specific exception classes.

## Input/Output Helpers

- `uvideo/io/text_loader.py` - loads `input/texts/001.txt`.
- `uvideo/io/file_utils.py` - shared file-system helpers.

## Fonts

- `uvideo/fonts/font_loader.py` - resolves `TEXT_FONT_NAME` or
  `TEXT_FONT_CUSTOM_PATH` and loads text/debug fonts.

## Graphics

- `uvideo/graphics/background.py` - builds color, image, or video background
  frames with cover-resize and basic image adjustments.
- `uvideo/graphics/layers.py` - middle overlay layer plus safe video/text fade
  multipliers.
- `uvideo/graphics/draw_utils.py` - shared drawing helpers.
- `uvideo/graphics/text_wrap.py` - wraps text by rendered pixel width and
  measures line metrics.
- `uvideo/graphics/text_draw.py` - draws text with alignment, opacity, stroke,
  and basic justify support.
- `uvideo/graphics/debug_layout.py` - safe-frame and text-box debug overlays.

## Text Modes

- `uvideo/text_modes/static_mode.py` - static centered text.
- `uvideo/text_modes/pages_mode.py` - paged text with optional page indicator.
- `uvideo/text_modes/scroll_mode.py` - vertical scrolling text.
- `uvideo/text_modes/typewriter_mode.py` - typewriter reveal effect.
- `uvideo/text_modes/text_transform.py` - applies configured text transforms
  before wrapping and duration calculation.

## Render

- `uvideo/render/text_data.py` - prepares wrapped lines, metrics, and pages.
- `uvideo/render/duration.py` - calculates duration from `TEXT_MODE`.
- `uvideo/render/frame_renderer.py` - builds the MoviePy `make_frame(t)`
  callback from background, middle, debug, text, and fade layers.
- `uvideo/render/video_writer.py` - main render pipeline: config validation,
  text loading/transform, fonts, duration, preview mode, MP4 mode, audio, log,
  and console summary.

## Audio

- `uvideo/audio/audio_loader.py` - attaches optional audio, loop, volume, and
  MoviePy v2 audio fade effects when `USE_AUDIO=True`.

## Docs

- `docs/00_START_HERE.md` - original project start document.
- `docs/01_CODEX_MODULING.md` - original modularization task document.
- `docs/CONFIG_REFERENCE.md` - v0.5.0 configuration reference.
- `docs/PROJECT_STATE.md` - current project state.
- `docs/MIGRATION_REPORT.md` - monolith-to-modular migration report.
- `docs/FILE_MAP.md` - this file map.

Local task documents such as `docs/02_CODEX_WORK.md`,
`docs/03_CODEX_WORK.md`, `docs/04_CODEX_WORK.md`, `docs/05_CODEX_WORK.md`,
and `docs/06_CODEX_WORK.md` are excluded locally and are not intended for the
public repository.
