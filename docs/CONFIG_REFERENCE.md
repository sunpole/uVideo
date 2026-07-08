# uVideo Configuration Reference

All user-facing v0.6.0 settings live in `uvideo/config.py`. Edit the file,
then run `python app.py`.

## Run Modes

- `PROJECT_VERSION = "0.6.0"`.
- `RENDER_MODE` - `video`, `preview`, or `both`.
- `BATCH_MODE` - when false, render `TEXT_INPUT_NAME`; when true, render all
  `*.txt` from `input/{BATCH_INPUT_DIR_NAME}/`.

## Batch

- `BATCH_INPUT_DIR_NAME` - default `texts`.
- `BATCH_OUTPUT_NAME_PATTERN` - default `video_{index:03d}_{slug}.mp4`.
- `BATCH_SKIP_EMPTY_TEXTS` - skip empty inputs.
- `BATCH_CONTINUE_ON_ERROR` - continue after failed jobs.
- `BATCH_SAVE_INDIVIDUAL_PREVIEWS` - save per-job PNG previews.
- `BATCH_PREVIEW_NAME_PATTERN` - default `preview_{index:03d}_{slug}.png`.

## Templates

- `USE_TEMPLATE` - enable JSON template overlay.
- `TEMPLATE_NAME` - loads `templates/{TEMPLATE_NAME}.json`.
- `TEMPLATES_DIR_NAME` - template folder name.

Template values are applied over `config.py` before validation. Unknown and
unsafe path keys are ignored with a warning. Color arrays such as
`[255, 255, 255]` are converted to tuples.

## History

- `HISTORY_ENABLED` - append render results to JSONL.
- `HISTORY_DIR_NAME` - default `history`.
- `HISTORY_FILE_NAME` - default `render_history.jsonl`.

## Video, Preview, Duration

- `VIDEO_W`, `VIDEO_H` - default `1080x1920`.
- `OUTPUT_VIDEO_NAME` - single-mode MP4 filename.
- `PREVIEW_SECOND`, `PREVIEW_OUTPUT_NAME` - preview settings.
- `AUTO_DURATION`, `DURATION`, `MIN_DURATION`, `MAX_DURATION` - duration policy.

## Text

- `TEXT_INPUT_NAME` - single-mode text file name inside `input/texts/`.
- `TEXT_MODE` - `static`, `pages`, `scroll`, or `typewriter`.
- `TEXT_TRANSFORM` - `none`, `upper`, `lower`, `title`, or `sentence`.
- `TEXT_HORIZONTAL_ALIGN` - `left`, `center`, `right`, or `justify`.
- `TEXT_VERTICAL_ALIGN` - `top`, `center`, or `bottom`.
- `TEXT_FONT_SIZE`, `TEXT_FONT_NAME`, `TEXT_FONT_CUSTOM_PATH` - font settings.
- `TEXT_COLOR`, `TEXT_OPACITY`, `TEXT_STROKE_*` - text styling.
- `TEXT_BOX_*`, `TEXT_PADDING_*` - text box layout.

Text transform is applied before wrapping, duration calculation, and subtitle
export.

## Debug And Layers

- `DEBUG_MODE` - disable for a final clean video.
- `SHOW_SAFE_FRAMES`, `SHOW_FULL_CANVAS_FRAME`, `SHOW_TEXT_BOX_DEBUG`,
  `SHOW_DEBUG_LABELS` - debug overlays.
- `BACKGROUND_LAYER_MODE` - `color`, `image`, or `video`.
- `BACKGROUND_COLOR`, `BACKGROUND_IMAGE_*`, `BACKGROUND_VIDEO_*` - background
  source and adjustments.
- `MIDDLE_LAYER_ENABLED`, `MIDDLE_LAYER_*` - solid overlay between background
  and text.
- `TEXT_LAYER_ENABLED` - text layer toggle.

## Fade

- `VIDEO_FADE_IN_SECONDS`, `VIDEO_FADE_OUT_SECONDS` - fade through black.
- `TEXT_FADE_IN_SECONDS`, `TEXT_FADE_OUT_SECONDS` - opacity multiplier.
- `OUTPUT_AUDIO_FADE_IN_SECONDS`, `OUTPUT_AUDIO_FADE_OUT_SECONDS` - final audio
  fade.

## Audio

- `BACKGROUND_VIDEO_AUDIO_MODE` - `mute`, `source`, `external`, or `mix`.
- `USE_AUDIO` - enables external `AUDIO_FILE_NAME` only.
- `BACKGROUND_VIDEO_AUDIO_VOLUME`, `EXTERNAL_AUDIO_VOLUME` - mix levels.
- `AUDIO_LOOP_IF_SHORT`, `AUDIO_CUT_IF_LONG` - duration fitting.

Default audio behavior is mute/off.

## Subtitles

- `SUBTITLES_ENABLED` - writes SRT files when true.
- `SUBTITLES_FORMAT = "srt"` - only SRT is supported in v0.6.0.
- `SUBTITLES_OUTPUT_NAME_PATTERN` - default `subtitles_{index:03d}_{slug}.srt`.
- `SUBTITLES_MODE` - `full`, `pages`, or `lines`.

Subtitles are exported as files only; they are not burned into the video.

## Encoding And Logging

- `FPS = 24`.
- `VIDEO_CODEC = "libx264"`; NVENC is intentionally unsupported.
- `VIDEO_BITRATE = "8000k"`.
- `LOG_FILE_NAME`, `LOG_MAX_BYTES`, `LOG_BACKUP_COUNT` - rotating log settings.

## Validation

`uvideo/config_validation.py` validates supported modes, booleans, dimensions,
opacities, patterns, assets, template existence, subtitle modes, audio modes,
history path creation, and blocks `h264_nvenc`.
