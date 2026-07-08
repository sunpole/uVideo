# uVideo File Map

## Entrypoint

- `app.py` - CLI entrypoint; configures logging and calls `render_video()`.

## Core Package

- `uvideo/config.py` - central user settings for v0.6.0.
- `uvideo/config_validation.py` - validation for modes, assets, patterns, codec,
  history, templates, audio, and subtitles.
- `uvideo/paths.py` - project paths and dynamic path helpers.
- `uvideo/constants.py` - supported modes and stable constants.
- `uvideo/logging_setup.py` - console and rotating file logging.

## Rendering

- `uvideo/render/video_writer.py` - single/batch orchestration and top-level
  render summary.
- `uvideo/render/frame_renderer.py` - shared frame renderer for preview and MP4.
- `uvideo/render/duration.py` - duration calculation.
- `uvideo/render/text_data.py` - wrap, metrics, and page data.

## Features

- `uvideo/queue/` - sequential `RenderJob` queue builder and runner.
- `uvideo/templates/` - JSON template loader.
- `uvideo/history/` - JSONL history writer.
- `uvideo/subtitles/` - SRT export.
- `uvideo/audio/` - external/background audio routing and fades.
- `uvideo/text_modes/` - static, pages, scroll, typewriter, and transform logic.
- `uvideo/graphics/` - background, text drawing, debug overlays, and layers.
- `uvideo/fonts/` - font loading.
- `uvideo/io/` - file utilities and text loading.

## Source Assets

- `templates/simple_dark.json` - simple clean dark template.
- `templates/bible_scroll.json` - warm scroll template.
- `templates/quote_static.json` - centered quote template.
- `input/texts/001.txt` - default text input.

## Runtime Outputs

- `output/` - generated videos, previews, and SRT files.
- `logs/render.log` - render log.
- `history/render_history.jsonl` - JSONL render history.

Runtime outputs and task documents such as `docs/08_CODEX_WORK.md` are local
only and are not intended for the public repository.
