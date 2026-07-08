"""Project paths used by the renderer."""

from pathlib import Path

from uvideo import config

PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_DIR = PROJECT_DIR / "input"
OUTPUT_DIR = PROJECT_DIR / "output"
LOGS_DIR = PROJECT_DIR / "logs"


def text_path() -> Path:
    return INPUT_DIR / "texts" / config.TEXT_INPUT_NAME


def batch_texts_dir() -> Path:
    return INPUT_DIR / config.BATCH_INPUT_DIR_NAME


def output_image_path() -> Path:
    return OUTPUT_DIR / config.PREVIEW_OUTPUT_NAME


def output_video_path() -> Path:
    return OUTPUT_DIR / config.OUTPUT_VIDEO_NAME


def background_image_path() -> Path:
    return INPUT_DIR / "backgrounds" / config.BACKGROUND_IMAGE_NAME


def background_video_path() -> Path:
    return INPUT_DIR / "backgrounds" / config.BACKGROUND_VIDEO_NAME


def audio_path() -> Path:
    return INPUT_DIR / "music" / config.AUDIO_FILE_NAME


def templates_dir() -> Path:
    return PROJECT_DIR / config.TEMPLATES_DIR_NAME


def template_path() -> Path:
    return templates_dir() / f"{config.TEMPLATE_NAME}.json"


def history_dir() -> Path:
    return PROJECT_DIR / config.HISTORY_DIR_NAME


def history_path() -> Path:
    return history_dir() / config.HISTORY_FILE_NAME


def render_log_path() -> Path:
    return LOGS_DIR / config.LOG_FILE_NAME


# Backward-compatible default path constants. New code should prefer functions
# or job-specific paths when config values may be overridden at runtime.
TEXT_PATH = text_path()
OUTPUT_IMAGE_PATH = output_image_path()
OUTPUT_VIDEO_PATH = output_video_path()
BACKGROUND_IMAGE_PATH = background_image_path()
BACKGROUND_VIDEO_PATH = background_video_path()
AUDIO_PATH = audio_path()
TEMPLATES_DIR = templates_dir()
TEMPLATE_PATH = template_path()
HISTORY_DIR = history_dir()
HISTORY_PATH = history_path()
RENDER_LOG_PATH = render_log_path()
