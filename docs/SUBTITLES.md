# Subtitles

v0.6.0 can export simple `.srt` files. It does not burn subtitles into the
video.

Enable SRT export in `uvideo/config.py`:

```python
SUBTITLES_ENABLED = True
SUBTITLES_FORMAT = "srt"
SUBTITLES_MODE = "pages"
```

Output name pattern:

```python
SUBTITLES_OUTPUT_NAME_PATTERN = "subtitles_{index:03d}_{slug}.srt"
```

Modes:

- `full` - one subtitle block from `00:00:00,000` to the render duration.
- `pages` - subtitle blocks based on page splits and `PAGE_SECONDS`.
- `lines` - wrapped lines distributed evenly over the duration.

No ASS export, speech recognition, or automatic voice timing is included yet.
