# uVideo / Video Factory

uVideo is a local Python project for generating vertical 1080x1920 videos from
text. It uses MoviePy v2 style, Pillow, NumPy, FFmpeg, and the `libx264` codec.

## Current Version

- Development version: `0.6.0`
- Latest release baseline: `v0.5.0`
- Architecture: modular package in `uvideo/`
- User configuration: `uvideo/config.py`
- Python: 3.13.14
- MoviePy requirement pin: 2.2.1
- NumPy: 2.2.6
- Pillow: 11.3.0
- python-dotenv: 1.2.2
- Codec: `libx264`
- NVENC: intentionally unused

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run

```powershell
.\.venv\Scripts\python.exe app.py
```

The CLI entry point remains `python app.py`. Programmatic rendering remains:

```python
from uvideo.render.video_writer import render_video
```

## Outputs

Single mode writes:

- `output/uvideo_text_modes.mp4`
- `logs/render.log`
- `history/render_history.jsonl` when `HISTORY_ENABLED=True`

Preview output is written when `RENDER_MODE` is `"preview"` or `"both"`:

- `output/preview_frame.png`

Batch mode writes videos and previews from configured patterns:

- `output/video_{index:03d}_{slug}.mp4`
- `output/preview_{index:03d}_{slug}.png`

SRT export writes:

- `output/subtitles_{index:03d}_{slug}.srt`

## Configuration

Edit `uvideo/config.py` to change render behavior. v0.6.0 adds:

- batch render from `input/texts/*.txt`
- sequential render queue
- JSON templates from `templates/`
- JSONL render history
- background-video/external audio routing
- preview/video/both render modes
- text transform, alignment, opacity, stroke opacity
- middle overlay layer
- SRT subtitle export

For a final clean video, set `DEBUG_MODE = False`.

Useful docs:

- `docs/CONFIG_REFERENCE.md`
- `docs/BATCH_RENDER.md`
- `docs/TEMPLATES.md`
- `docs/HISTORY.md`
- `docs/SUBTITLES.md`
- `docs/AUDIO.md`
- `docs/GUI_PLAN.md`

## Defaults

The default visual behavior stays close to v0.5.0:

- `BATCH_MODE = False`
- `USE_TEMPLATE = False`
- `SUBTITLES_ENABLED = False`
- `BACKGROUND_VIDEO_AUDIO_MODE = "mute"`
- `TEXT_MODE = "scroll"`
- `DEBUG_MODE = True`
- `VIDEO_W = 1080`
- `VIDEO_H = 1920`
- `FPS = 24`
- `VIDEO_CODEC = "libx264"`

## Current Limits

v0.6.0 is still a local config-driven renderer. It does not include GUI, EXE
packaging, Android export, asynchronous queues, speech recognition, burned-in
subtitles, or autopublishing.

## License

This project is proprietary and source-available for review only. See
`LICENSE.md`.
