# Audio Control

Default audio behavior is muted:

```python
BACKGROUND_VIDEO_AUDIO_MODE = "mute"
USE_AUDIO = False
```

Available `BACKGROUND_VIDEO_AUDIO_MODE` values:

- `mute` - no final audio.
- `source` - use audio from the background video.
- `external` - use `input/music/{AUDIO_FILE_NAME}` when `USE_AUDIO=True`.
- `mix` - combine background video audio and external audio.

Volume settings:

```python
BACKGROUND_VIDEO_AUDIO_VOLUME = 0.4
EXTERNAL_AUDIO_VOLUME = 0.5
```

Duration fitting:

```python
AUDIO_LOOP_IF_SHORT = True
AUDIO_CUT_IF_LONG = True
```

Final audio fades:

```python
OUTPUT_AUDIO_FADE_IN_SECONDS = 0.0
OUTPUT_AUDIO_FADE_OUT_SECONDS = 1.0
```

If source audio is requested without `BACKGROUND_LAYER_MODE = "video"`, uVideo
logs a warning and continues without background audio. If optional MoviePy audio
effects are unavailable, uVideo logs a warning instead of failing when audio is
disabled.
