# uVideo / Video Factory

uVideo is a local Python project for generating vertical 1080x1920 videos from
text. It renders one text file into a debug-friendly MP4 using MoviePy v2,
Pillow, NumPy, FFmpeg, and the `libx264` codec.

## Current Version

- Input text: `input/texts/001.txt`
- Preview image: `output/preview_frame.png`
- Final video: `output/uvideo_text_modes.mp4`
- Default codec: `libx264`
- NVENC: intentionally not used
- Python: 3.13.14
- Architecture: modular package in `uvideo/`

The original monolithic baseline is preserved as Git tag/release `v0.3.0`.
The `feature/moduling` branch contains the modular refactor without intended
visual behavior changes.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

## Run

```powershell
.\.venv\Scripts\python.exe app.py
```

## License

This project is proprietary and source-available for review only. See
`LICENSE.md`.
