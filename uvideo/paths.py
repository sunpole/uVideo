"""Project paths used by the renderer."""

from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent.parent

TEXT_PATH = PROJECT_DIR / "input" / "texts" / "001.txt"

OUTPUT_DIR = PROJECT_DIR / "output"
OUTPUT_IMAGE_PATH = OUTPUT_DIR / "preview_frame.png"
OUTPUT_VIDEO_PATH = OUTPUT_DIR / "uvideo_text_modes.mp4"

BACKGROUND_IMAGE_PATH = PROJECT_DIR / "input" / "backgrounds" / "bg_001.jpg"
AUDIO_PATH = PROJECT_DIR / "input" / "music" / "music_001.mp3"

LOGS_DIR = PROJECT_DIR / "logs"
RENDER_LOG_PATH = LOGS_DIR / "render.log"
