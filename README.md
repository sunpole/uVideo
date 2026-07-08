# uVideo / Video Factory

uVideo is a local Python project for generating vertical 1080x1920 videos from
text. It renders one text file into MP4 using MoviePy v2 style, Pillow, NumPy,
FFmpeg, and the `libx264` codec.

## Current Version

- Development version: `0.5.0`
- Stable modular baseline release: `v0.4.0`
- Original monolith baseline release: `v0.3.0`
- Architecture: modular package in `uvideo/`
- User configuration: `uvideo/config.py`
- Config validation: `uvideo/config_validation.py`
- Python: 3.13.14
- NumPy: 2.2.6
- Pillow: 11.3.0
- MoviePy requirement pin: 2.2.1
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

Default `RENDER_MODE = "video"` writes:

- `output/uvideo_text_modes.mp4`
- `logs/render.log`

When `RENDER_MODE` is `"preview"` or `"both"`, uVideo also writes:

- `output/preview_frame.png`

Runtime outputs, logs, caches, virtual environments, and release archives are
excluded from git.

## Configuration

Edit `uvideo/config.py` to change render behavior. The v0.5.0 configuration
adds:

- render modes: `video`, `preview`, `both`
- preview second and preview output filename
- text transform: `none`, `upper`, `lower`, `title`, `sentence`
- horizontal alignment: `left`, `center`, `right`, `justify`
- vertical alignment: `top`, `center`, `bottom`
- text opacity, stroke enable, stroke opacity
- background layer modes: `color`, `image`, `video`
- middle solid overlay layer
- video/text/audio fade settings
- audio loop and fade behavior
- encoding and rotating log settings

See `docs/CONFIG_REFERENCE.md` for the full setting reference.

For a final clean video, set `DEBUG_MODE = False` in `uvideo/config.py`.
For a preview-only run, set `RENDER_MODE = "preview"` and choose
`PREVIEW_SECOND`.

v0.5.0 is still a local single-project renderer. It does not include batch
rendering, a GUI, EXE packaging, or Android export.

## Defaults

The default visual baseline stays intentionally close to v0.4.0:

- `TEXT_MODE = "scroll"`
- `DEBUG_MODE = True`
- `VIDEO_W = 1080`
- `VIDEO_H = 1920`
- `FPS = 24`
- `VIDEO_CODEC = "libx264"`
- `BACKGROUND_LAYER_MODE = "color"`
- `BACKGROUND_COLOR = (10, 10, 10)`
- `MIDDLE_LAYER_ENABLED = False`, so the default output remains pixel-compatible
  with the modular baseline.

## License

This project is proprietary and source-available for review only. See
`LICENSE.md`.
