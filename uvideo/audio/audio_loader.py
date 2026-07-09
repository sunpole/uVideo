from __future__ import annotations

import logging

from moviepy import AudioFileClip, CompositeAudioClip, VideoFileClip, afx

from uvideo import config
from uvideo.exceptions import AssetNotFoundError
from uvideo.paths import audio_path, background_video_path

logger = logging.getLogger(__name__)


def apply_audio(clip, duration: float):
    """Attach configured final audio to a MoviePy clip."""
    mode = config.BACKGROUND_VIDEO_AUDIO_MODE
    if mode == "mute":
        return clip

    audio_clips = []
    source_handles = []

    if mode in {"source", "mix"}:
        source_audio, source_handle = _load_background_audio(duration)
        if source_audio is not None:
            audio_clips.append(source_audio)
        if source_handle is not None:
            source_handles.append(source_handle)

    if mode in {"external", "mix"}:
        external_audio = _load_external_audio(duration)
        if external_audio is not None:
            audio_clips.append(external_audio)

    if not audio_clips:
        _attach_audio_cleanup(clip, source_handles)
        return clip

    if len(audio_clips) == 1:
        final_audio = audio_clips[0]
    else:
        final_audio = CompositeAudioClip(audio_clips)

    final_audio = _apply_output_fades(final_audio)
    result = clip.with_audio(final_audio)
    _attach_audio_cleanup(result, source_handles)
    return result


def apply_audio_if_enabled(clip, duration: float):
    """Backward-compatible alias for the v0.5 public helper."""
    return apply_audio(clip, duration)


def _load_background_audio(duration: float):
    if config.BACKGROUND_LAYER_MODE != "video":
        logger.warning(
            "BACKGROUND_VIDEO_AUDIO_MODE=%s requires BACKGROUND_LAYER_MODE='video'; using mute for source audio.",
            config.BACKGROUND_VIDEO_AUDIO_MODE,
        )
        return None, None

    path = background_video_path()
    if not path.exists():
        logger.warning("Background video audio requested but file is missing: %s", path)
        return None, None

    video_clip = VideoFileClip(str(path), audio=True)
    audio = getattr(video_clip, "audio", None)
    if audio is None:
        logger.warning("Background video has no audio track: %s", path)
        return None, video_clip

    audio = _fit_audio_duration(audio, duration)
    audio = _scale_volume(audio, config.BACKGROUND_VIDEO_AUDIO_VOLUME, "background video audio volume")
    logger.info("Using background video audio: %s", path)
    return audio, video_clip


def _load_external_audio(duration: float):
    if not config.USE_AUDIO:
        logger.warning("External audio requested but USE_AUDIO=False; external audio is disabled.")
        return None

    path = audio_path()
    if not path.exists():
        raise AssetNotFoundError(f"Audio file not found: {path}")

    logger.info("Using external audio: %s", path)
    audio = AudioFileClip(str(path))
    audio = _fit_audio_duration(audio, duration)
    return _scale_volume(audio, config.EXTERNAL_AUDIO_VOLUME, "external audio volume")


def _fit_audio_duration(audio, duration: float):
    audio_duration = float(audio.duration or 0)

    if audio_duration > 0 and audio_duration < duration and config.AUDIO_LOOP_IF_SHORT:
        audio = _apply_audio_effect(audio, afx.AudioLoop(duration=duration), "audio loop")

    if duration > 0 and config.AUDIO_CUT_IF_LONG:
        if audio.duration is None or audio.duration > duration:
            audio = audio.subclipped(0, duration)

    return audio


def _scale_volume(audio, volume: float, label: str):
    if hasattr(audio, "with_volume_scaled"):
        return audio.with_volume_scaled(volume)

    logger.warning("%s is unavailable in this MoviePy build.", label)
    return audio


def _apply_output_fades(audio):
    fade_in = max(config.OUTPUT_AUDIO_FADE_IN_SECONDS, config.AUDIO_FADE_IN_SECONDS)
    fade_out = max(config.OUTPUT_AUDIO_FADE_OUT_SECONDS, config.AUDIO_FADE_OUT_SECONDS)

    if fade_in > 0:
        audio = _apply_audio_effect(audio, afx.AudioFadeIn(fade_in), "audio fade in")

    if fade_out > 0:
        audio = _apply_audio_effect(audio, afx.AudioFadeOut(fade_out), "audio fade out")

    return audio


def _apply_audio_effect(audio, effect, label: str):
    if not hasattr(audio, "with_effects"):
        logger.warning("%s is unavailable in this MoviePy build.", label)
        return audio

    try:
        return audio.with_effects([effect])
    except Exception as exc:
        logger.warning("Could not apply %s: %s", label, exc)
        return audio


def _attach_audio_cleanup(clip, source_handles: list) -> None:
    if source_handles:
        setattr(clip, "_uvideo_audio_source_clips", source_handles)
