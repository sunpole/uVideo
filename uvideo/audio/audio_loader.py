from __future__ import annotations

import logging

from moviepy import AudioFileClip, afx

from uvideo.config import (
    AUDIO_FADE_IN_SECONDS,
    AUDIO_FADE_OUT_SECONDS,
    AUDIO_LOOP_IF_SHORT,
    AUDIO_VOLUME,
    USE_AUDIO,
)
from uvideo.exceptions import AssetNotFoundError
from uvideo.paths import AUDIO_PATH

logger = logging.getLogger(__name__)


def apply_audio_if_enabled(clip, duration: float):
    """Attach configured audio to a MoviePy clip when USE_AUDIO is enabled."""
    if not USE_AUDIO:
        return clip

    if not AUDIO_PATH.exists():
        raise AssetNotFoundError(f"Audio file not found: {AUDIO_PATH}")

    logger.info("Applying audio: %s", AUDIO_PATH)
    audio = AudioFileClip(str(AUDIO_PATH))
    audio_duration = float(audio.duration or 0)

    if audio_duration > 0 and audio_duration < duration and AUDIO_LOOP_IF_SHORT:
        audio = _apply_audio_effect(audio, afx.AudioLoop(duration=duration), "audio loop")

    if duration > 0 and (audio.duration is None or audio.duration > duration):
        audio = audio.subclipped(0, duration)

    if hasattr(audio, "with_volume_scaled"):
        audio = audio.with_volume_scaled(AUDIO_VOLUME)
    else:
        logger.warning("Audio volume scaling is unavailable in this MoviePy build.")

    if AUDIO_FADE_IN_SECONDS > 0:
        audio = _apply_audio_effect(
            audio,
            afx.AudioFadeIn(AUDIO_FADE_IN_SECONDS),
            "audio fade in",
        )

    if AUDIO_FADE_OUT_SECONDS > 0:
        audio = _apply_audio_effect(
            audio,
            afx.AudioFadeOut(AUDIO_FADE_OUT_SECONDS),
            "audio fade out",
        )

    return clip.with_audio(audio)


def _apply_audio_effect(audio, effect, label: str):
    if not hasattr(audio, "with_effects"):
        logger.warning("%s is unavailable in this MoviePy build.", label)
        return audio

    try:
        return audio.with_effects([effect])
    except Exception as exc:
        logger.warning("Could not apply %s: %s", label, exc)
        return audio
