from pathlib import Path

SUPPORTED_RENDER_MODES = {"video", "preview", "both"}
SUPPORTED_TEXT_MODES = {"static", "pages", "scroll", "typewriter"}
SUPPORTED_TEXT_TRANSFORMS = {"none", "upper", "lower", "title", "sentence"}
SUPPORTED_HORIZONTAL_ALIGN = {"left", "center", "right", "justify"}
SUPPORTED_VERTICAL_ALIGN = {"top", "center", "bottom"}
SUPPORTED_BACKGROUND_LAYER_MODES = {"color", "image", "video"}
SUPPORTED_BACKGROUND_MODES = SUPPORTED_BACKGROUND_LAYER_MODES
SUPPORTED_MIDDLE_LAYER_MODES = {"solid"}
SUPPORTED_BACKGROUND_VIDEO_AUDIO_MODES = {"mute", "source", "external", "mix"}
SUPPORTED_SUBTITLES_FORMATS = {"srt"}
SUPPORTED_SUBTITLES_MODES = {"full", "pages", "lines"}
SUPPORTED_JOB_STATUSES = {"pending", "running", "success", "skipped", "error"}

FONT_PATHS = {
    "arial": Path("C:/Windows/Fonts/arial.ttf"),
    "calibri": Path("C:/Windows/Fonts/calibri.ttf"),
    "tahoma": Path("C:/Windows/Fonts/tahoma.ttf"),
}

TEXT_ENCODING = "utf-8"
