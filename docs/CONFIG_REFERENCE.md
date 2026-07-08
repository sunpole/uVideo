# uVideo Configuration Reference

All user-facing v0.5.0 settings live in `uvideo/config.py`. The renderer reads
these constants at process startup; edit the file, then run `python app.py`
again.

## Project / Run Mode

- `PROJECT_VERSION = "0.5.0"` - current development version.
- `RENDER_MODE` - `video`, `preview`, or `both`.
  - `video` writes only `output/uvideo_text_modes.mp4`.
  - `preview` writes only `output/preview_frame.png`.
  - `both` writes the preview PNG and MP4.

## Video Output

- `VIDEO_W`, `VIDEO_H` - output dimensions. Defaults: `1080x1920`.
- `OUTPUT_VIDEO_NAME` - MP4 filename inside `output/`.

## Preview

- `PREVIEW_SECOND` - timestamp used for preview PNG rendering.
- `PREVIEW_OUTPUT_NAME` - preview PNG filename inside `output/`.

## Duration

- `AUTO_DURATION` - when true, duration is calculated from `TEXT_MODE`.
- `DURATION` - manual duration when `AUTO_DURATION=False`.
- `MIN_DURATION`, `MAX_DURATION` - auto-duration clamp range.

## Text Source

- `TEXT_INPUT_NAME` - text file name inside `input/texts/`.

## Text Mode

- `TEXT_MODE` - `static`, `pages`, `scroll`, or `typewriter`.
- `PAGE_MAX_LINES`, `PAGE_SECONDS`, `SHOW_PAGE_NUMBER` - paged mode settings.
- `SCROLL_SPEED_PX_PER_SECOND`, `SCROLL_START_OFFSET`, `SCROLL_END_OFFSET` -
  scroll mode settings.
- `TYPEWRITER_CHARS_PER_SECOND`, `TYPEWRITER_HOLD_AFTER_FINISH`,
  `TYPEWRITER_SHOW_CURSOR`, `TYPEWRITER_CURSOR` - typewriter mode settings.

## Text Transform

- `TEXT_TRANSFORM` - `none`, `upper`, `lower`, `title`, or `sentence`.

The transform is applied immediately after text loading and before wrapping,
page splitting, and duration calculation.

## Text Layout

- `TEXT_HORIZONTAL_ALIGN` - `left`, `center`, `right`, or `justify`.
- `TEXT_VERTICAL_ALIGN` - `top`, `center`, or `bottom`.

`center` / `center` preserves the v0.4.0 default layout. `justify` is a basic
space-distribution implementation for lines that contain spaces; single-word
lines fall back to left alignment inside the text box.

## Text Style

- `TEXT_FONT_SIZE` - main text font size.
- `TEXT_FONT_NAME` - built-in Windows font key: `arial`, `calibri`, or `tahoma`.
- `TEXT_FONT_CUSTOM_PATH` - absolute or relative path to a custom font file.
- `TEXT_LINE_GAP` - line spacing in pixels.
- `TEXT_COLOR` - RGB text color tuple.
- `TEXT_OPACITY` - text alpha from `0.0` to `1.0`.
- `TEXT_STROKE_ENABLED` - enables or disables stroke drawing.
- `TEXT_STROKE_COLOR` - RGB stroke color tuple.
- `TEXT_STROKE_OPACITY` - stroke alpha from `0.0` to `1.0`.
- `TEXT_STROKE_WIDTH` - stroke width in pixels.

## Text Box

- `TEXT_BOX_X`, `TEXT_BOX_Y` - text box position.
- `TEXT_BOX_W`, `TEXT_BOX_H` - text box size.
- `TEXT_PADDING_X`, `TEXT_PADDING_Y` - inner padding.

## Safe Frames / Debug

- `DEBUG_MODE` - master debug layout switch.
- `SHOW_SAFE_FRAMES`, `SHOW_FULL_CANVAS_FRAME`, `SHOW_TEXT_BOX_DEBUG`,
  `SHOW_DEBUG_LABELS` - debug layer toggles.
- `SAFE_FRAMES` - safe-zone rectangles.
- `TEXT_BOX_DEBUG_*` and `DEBUG_LABEL_*` - debug styling.

Set `DEBUG_MODE = False` before rendering a final clean video without safe
frames and text-box guides.

## Background Layer

- `BACKGROUND_LAYER_MODE` - `color`, `image`, or `video`.
- `BACKGROUND_MODE` - backward-compatible alias retained for old references.
- `BACKGROUND_COLOR` - RGB color for color mode.
- `BACKGROUND_OPACITY` - opacity for color/image backgrounds over black.
- `BACKGROUND_IMAGE_NAME` - image file inside `input/backgrounds/`.
- `BACKGROUND_IMAGE_BRIGHTNESS`, `BACKGROUND_IMAGE_CONTRAST`,
  `BACKGROUND_IMAGE_SATURATION`, `BACKGROUND_IMAGE_GAMMA` - image adjustments.
- `BACKGROUND_VIDEO_NAME` - video file inside `input/backgrounds/`.
- `BACKGROUND_VIDEO_START` - starting timestamp for video backgrounds.
- `BACKGROUND_VIDEO_OPACITY`, `BACKGROUND_VIDEO_BRIGHTNESS`,
  `BACKGROUND_VIDEO_CONTRAST`, `BACKGROUND_VIDEO_SATURATION` - video-frame
  adjustments.

Video background mode uses MoviePy `VideoFileClip` frames and cover-resizes
them to the output canvas. Background video audio is not mixed into the final
clip; use the `Audio` section for soundtrack audio.

## Middle Overlay Layer

- `MIDDLE_LAYER_ENABLED` - toggles the middle layer.
- `MIDDLE_LAYER_MODE = "solid"` - currently supported middle layer mode.
- `MIDDLE_LAYER_COLOR` - RGB overlay color.
- `MIDDLE_LAYER_OPACITY` - alpha from `0.0` to `1.0`.
- `MIDDLE_LAYER_X`, `MIDDLE_LAYER_Y`, `MIDDLE_LAYER_W`, `MIDDLE_LAYER_H` -
  overlay rectangle.

The middle layer is disabled by default, so it does not change the baseline
output. Enable it when a solid overlay is needed between background and text.

## Text Layer

- `TEXT_LAYER_ENABLED` - toggles the rendered text layer.

## Fade Effects

- `VIDEO_FADE_IN_SECONDS`, `VIDEO_FADE_OUT_SECONDS` - full-frame fade through
  safe darkening.
- `TEXT_FADE_IN_SECONDS`, `TEXT_FADE_OUT_SECONDS` - text opacity fade.
- `AUDIO_FADE_IN_SECONDS`, `AUDIO_FADE_OUT_SECONDS` - MoviePy v2 audio fade
  effects when `USE_AUDIO=True`.

If an audio effect is unavailable in the installed MoviePy build, uVideo logs a
warning and continues.

## Audio

- `USE_AUDIO` - attaches audio when true.
- `AUDIO_FILE_NAME` - audio file inside `input/music/`.
- `AUDIO_VOLUME` - volume multiplier from `0.0` to `1.0`.
- `AUDIO_LOOP_IF_SHORT` - loops audio to match video duration when possible.

## Quality / Encoding

- `FPS = 24` - default frame rate.
- `VIDEO_CODEC = "libx264"` - production codec; NVENC is intentionally unused.
- `VIDEO_BITRATE = "8000k"` - FFmpeg bitrate string.

## Logging

- `LOG_FILE_NAME = "render.log"` - log filename inside `logs/`.
- `LOG_MAX_BYTES`, `LOG_BACKUP_COUNT` - rotating log settings.

## Validation

`uvideo/config_validation.py` checks supported modes, positive dimensions and
FPS, duration/fade ranges, opacity ranges, font config, codec, bitrate, and
asset existence for enabled image/video/audio modes before rendering starts.

## Current Limits

v0.5.0 is a local single-project renderer. It does not provide batch rendering,
a GUI, EXE packaging, or Android export.
