"""Central user configuration for uVideo.

Edit this file to tune generated videos. Constants use uppercase names so they
are easy to find from docs and safe to import from renderer modules.
"""

# ============================================================
# 1. Project / run mode
# ============================================================

PROJECT_VERSION = "0.6.0"

# "video"   - render only MP4
# "preview" - render only one PNG frame at PREVIEW_SECOND
# "both"    - render PNG preview and MP4
RENDER_MODE = "video"


# ============================================================
# 2. Batch render
# ============================================================

BATCH_MODE = False
BATCH_INPUT_DIR_NAME = "texts"
BATCH_OUTPUT_NAME_PATTERN = "video_{index:03d}_{slug}.mp4"
BATCH_SKIP_EMPTY_TEXTS = True
BATCH_CONTINUE_ON_ERROR = True
BATCH_SAVE_INDIVIDUAL_PREVIEWS = True
BATCH_PREVIEW_NAME_PATTERN = "preview_{index:03d}_{slug}.png"


# ============================================================
# 3. Templates
# ============================================================

USE_TEMPLATE = False
TEMPLATE_NAME = "simple_dark"
TEMPLATES_DIR_NAME = "templates"


# ============================================================
# 4. History
# ============================================================

HISTORY_ENABLED = True
HISTORY_DIR_NAME = "history"
HISTORY_FILE_NAME = "render_history.jsonl"


# ============================================================
# 5. Video output
# ============================================================

VIDEO_W = 1080
VIDEO_H = 1920
OUTPUT_VIDEO_NAME = "uvideo_text_modes.mp4"


# ============================================================
# 6. Preview
# ============================================================

PREVIEW_SECOND = 0.0
PREVIEW_OUTPUT_NAME = "preview_frame.png"


# ============================================================
# 7. Render mode / duration
# ============================================================

AUTO_DURATION = True
DURATION = 10
MIN_DURATION = 2
MAX_DURATION = 60


# ============================================================
# 8. Text source
# ============================================================

TEXT_INPUT_NAME = "001.txt"


# ============================================================
# 9. Text mode
# ============================================================

# "static", "pages", "scroll", "typewriter"
TEXT_MODE = "scroll"

# Pages mode
PAGE_MAX_LINES = 6
PAGE_SECONDS = 4
SHOW_PAGE_NUMBER = True

# Scroll mode
SCROLL_SPEED_PX_PER_SECOND = 85
SCROLL_START_OFFSET = 120
SCROLL_END_OFFSET = 120

# Typewriter mode
TYPEWRITER_CHARS_PER_SECOND = 18
TYPEWRITER_HOLD_AFTER_FINISH = 2
TYPEWRITER_SHOW_CURSOR = True
TYPEWRITER_CURSOR = "|"


# ============================================================
# 10. Text transform
# ============================================================

# "none", "upper", "lower", "title", "sentence"
TEXT_TRANSFORM = "none"


# ============================================================
# 11. Text layout
# ============================================================

# "left", "center", "right", "justify"
TEXT_HORIZONTAL_ALIGN = "center"

# "top", "center", "bottom"
TEXT_VERTICAL_ALIGN = "center"


# ============================================================
# 12. Text style
# ============================================================

TEXT_FONT_SIZE = 62
TEXT_FONT_NAME = "arial"
TEXT_FONT_CUSTOM_PATH = ""
TEXT_LINE_GAP = 18

TEXT_COLOR = (255, 255, 255)
TEXT_OPACITY = 1.0

TEXT_STROKE_ENABLED = True
TEXT_STROKE_COLOR = (0, 0, 0)
TEXT_STROKE_OPACITY = 1.0
TEXT_STROKE_WIDTH = 2


# ============================================================
# 13. Text box
# ============================================================

TEXT_BOX_X = 140
TEXT_BOX_Y = 520
TEXT_BOX_W = 800
TEXT_BOX_H = 820
TEXT_PADDING_X = 45
TEXT_PADDING_Y = 45


# ============================================================
# 14. Safe frames / debug
# ============================================================

DEBUG_MODE = True

SHOW_SAFE_FRAMES = True
SHOW_FULL_CANVAS_FRAME = True
SHOW_TEXT_BOX_DEBUG = True
SHOW_DEBUG_LABELS = True

FULL_CANVAS_FRAME_COLOR = (120, 120, 120)
DEBUG_LABEL_COLOR = (200, 200, 200)
DEBUG_LABEL_FONT_SIZE = 26

SAFE_FRAMES = [
    (50, (255, 0, 0), "50 px / 980x1820"),
    (100, (0, 255, 0), "100 px / 880x1720"),
    (150, (0, 180, 255), "150 px / 780x1620"),
    (200, (255, 0, 255), "200 px / 680x1520"),
]

TEXT_BOX_DEBUG_COLOR = (255, 230, 0)
TEXT_BOX_DEBUG_WIDTH = 5
TEXT_BOX_DEBUG_DASH = 22
TEXT_BOX_DEBUG_GAP = 14


# ============================================================
# 15. Background layer
# ============================================================

# "color", "image", "video"
BACKGROUND_LAYER_MODE = "color"
BACKGROUND_MODE = BACKGROUND_LAYER_MODE  # Backward-compatible alias.

BACKGROUND_COLOR = (10, 10, 10)
BACKGROUND_OPACITY = 1.0

BACKGROUND_IMAGE_NAME = "bg_001.jpg"
BACKGROUND_IMAGE_BRIGHTNESS = 1.0
BACKGROUND_IMAGE_CONTRAST = 1.0
BACKGROUND_IMAGE_SATURATION = 1.0
BACKGROUND_IMAGE_GAMMA = 1.0

BACKGROUND_VIDEO_NAME = "bg_001.mp4"
BACKGROUND_VIDEO_START = 0.0
BACKGROUND_VIDEO_OPACITY = 1.0
BACKGROUND_VIDEO_BRIGHTNESS = 1.0
BACKGROUND_VIDEO_CONTRAST = 1.0
BACKGROUND_VIDEO_SATURATION = 1.0

# Legacy setting kept disabled. Use the middle layer for dark overlays.
DARK_OVERLAY_OPACITY = 0.0


# ============================================================
# 16. Middle overlay layer
# ============================================================

MIDDLE_LAYER_ENABLED = False
MIDDLE_LAYER_MODE = "solid"
MIDDLE_LAYER_COLOR = (0, 0, 0)
MIDDLE_LAYER_OPACITY = 0.35
MIDDLE_LAYER_X = 0
MIDDLE_LAYER_Y = 0
MIDDLE_LAYER_W = VIDEO_W
MIDDLE_LAYER_H = VIDEO_H


# ============================================================
# 17. Text layer
# ============================================================

TEXT_LAYER_ENABLED = True


# ============================================================
# 18. Fade effects
# ============================================================

VIDEO_FADE_IN_SECONDS = 0.0
VIDEO_FADE_OUT_SECONDS = 0.0

TEXT_FADE_IN_SECONDS = 0.0
TEXT_FADE_OUT_SECONDS = 0.0

AUDIO_FADE_IN_SECONDS = 0.0
AUDIO_FADE_OUT_SECONDS = 1.0
OUTPUT_AUDIO_FADE_IN_SECONDS = 0.0
OUTPUT_AUDIO_FADE_OUT_SECONDS = 1.0


# ============================================================
# 19. Audio
# ============================================================

USE_AUDIO = False
AUDIO_FILE_NAME = "music_001.mp3"
AUDIO_VOLUME = 0.5
AUDIO_LOOP_IF_SHORT = True
AUDIO_CUT_IF_LONG = True

# "mute", "source", "external", "mix"
BACKGROUND_VIDEO_AUDIO_MODE = "mute"
BACKGROUND_VIDEO_AUDIO_VOLUME = 0.4
EXTERNAL_AUDIO_VOLUME = 0.5


# ============================================================
# 20. Subtitles
# ============================================================

SUBTITLES_ENABLED = False
SUBTITLES_FORMAT = "srt"
SUBTITLES_OUTPUT_NAME_PATTERN = "subtitles_{index:03d}_{slug}.srt"
SUBTITLES_MODE = "pages"


# ============================================================
# 21. Quality / encoding
# ============================================================

FPS = 24
VIDEO_CODEC = "libx264"
VIDEO_BITRATE = "8000k"


# ============================================================
# 22. Logging
# ============================================================

LOG_FILE_NAME = "render.log"
LOG_MAX_BYTES = 1_000_000
LOG_BACKUP_COUNT = 3
