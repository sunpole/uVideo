from __future__ import annotations

import logging

from moviepy import AudioFileClip

from uvideo.config import AUDIO_VOLUME, USE_AUDIO
from uvideo.exceptions import AssetNotFoundError
from uvideo.paths import AUDIO_PATH

logger = logging.getLogger(__name__)


def apply_audio_if_enabled(clip, duration: float):
    """Attach configured audio to a MoviePy clip when USE_AUDIO is enabled."""
    if not USE_AUDIO:
        return clip

    if not AUDIO_PATH.exists():
        raise AssetNotFoundError(f"Не найден аудиофайл: {AUDIO_PATH}")

    logger.info("Applying audio: %s", AUDIO_PATH)
    audio = AudioFileClip(str(AUDIO_PATH))

    if audio.duration > duration:
        audio = audio.subclipped(0, duration)

    if hasattr(audio, "with_volume_scaled"):
        audio = audio.with_volume_scaled(AUDIO_VOLUME)

    return clip.with_audio(audio)
