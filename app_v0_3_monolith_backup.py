from pathlib import Path
import math
import time

import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
from moviepy import VideoClip, AudioFileClip


# ============================================================
# uVideo / Video Factory
# app.py
# Версия: 0.3.0-text-modes
#
# Рабочее окружение:
# Python 3.13.14
# moviepy==2.2.1
# numpy==2.2.6
# pillow==11.3.0
# ffmpeg / libx264
# ============================================================


# ============================================================
# 1. ПУТИ
# ============================================================

PROJECT_DIR = Path(__file__).parent

TEXT_PATH = PROJECT_DIR / "input" / "texts" / "001.txt"

OUTPUT_DIR = PROJECT_DIR / "output"
OUTPUT_IMAGE_PATH = OUTPUT_DIR / "preview_frame.png"
OUTPUT_VIDEO_PATH = OUTPUT_DIR / "uvideo_text_modes.mp4"

BACKGROUND_IMAGE_PATH = PROJECT_DIR / "input" / "backgrounds" / "bg_001.jpg"
AUDIO_PATH = PROJECT_DIR / "input" / "music" / "music_001.mp3"


# ============================================================
# 2. ОСНОВНЫЕ ПАРАМЕТРЫ ВИДЕО
# ============================================================

VIDEO_W = 1080
VIDEO_H = 1920

# Если AUTO_DURATION = True, длительность будет считаться автоматически
# для scroll/pages/typewriter.
AUTO_DURATION = True

# Ручная длительность, если AUTO_DURATION = False.
DURATION = 10

MIN_DURATION = 2
MAX_DURATION = 60

FPS = 24

VIDEO_CODEC = "libx264"
VIDEO_BITRATE = "8000k"

# Для быстрых тестов:
# FPS = 24
# VIDEO_BITRATE = "5000k"


# ============================================================
# 3. РЕЖИМЫ ТЕКСТА
# ============================================================

# Варианты:
# "static"      — весь текст статично по центру
# "pages"       — текст делится на страницы
# "scroll"      — плавная прокрутка снизу вверх
# "typewriter"  — эффект печатной машинки
TEXT_MODE = "scroll"

# Для pages:
PAGE_MAX_LINES = 6
PAGE_SECONDS = 4
SHOW_PAGE_NUMBER = True

# Для scroll:
SCROLL_SPEED_PX_PER_SECOND = 85
SCROLL_START_OFFSET = 120
SCROLL_END_OFFSET = 120

# Для typewriter:
TYPEWRITER_CHARS_PER_SECOND = 18
TYPEWRITER_HOLD_AFTER_FINISH = 2
TYPEWRITER_SHOW_CURSOR = True
TYPEWRITER_CURSOR = "|"


# ============================================================
# 4. ФОН
# ============================================================

# Варианты:
# "color" — однотонный фон
# "image" — картинка input/backgrounds/bg_001.jpg
BACKGROUND_MODE = "color"

BACKGROUND_COLOR = (10, 10, 10)

BACKGROUND_IMAGE_BRIGHTNESS = 0.75
BACKGROUND_IMAGE_CONTRAST = 1.15

# Затемнение поверх фона.
# 0.0 — нет затемнения.
# 1.0 — полностью чёрный экран.
DARK_OVERLAY_OPACITY = 0.0


# ============================================================
# 5. ТЕКСТОВОЕ ПОЛЕ
# ============================================================

TEXT_BOX_X = 140
TEXT_BOX_Y = 520
TEXT_BOX_W = 800
TEXT_BOX_H = 820

TEXT_PADDING_X = 45
TEXT_PADDING_Y = 45

TEXT_FONT_SIZE = 62
TEXT_LINE_GAP = 18

TEXT_COLOR = (255, 255, 255)
TEXT_STROKE_COLOR = (0, 0, 0)
TEXT_STROKE_WIDTH = 2


# ============================================================
# 6. DEBUG-РАМКИ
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
    (50,  (255, 0, 0),     "50 px / 980x1820"),
    (100, (0, 255, 0),     "100 px / 880x1720"),
    (150, (0, 180, 255),   "150 px / 780x1620"),
    (200, (255, 0, 255),   "200 px / 680x1520"),
]

TEXT_BOX_DEBUG_COLOR = (255, 230, 0)
TEXT_BOX_DEBUG_WIDTH = 5
TEXT_BOX_DEBUG_DASH = 22
TEXT_BOX_DEBUG_GAP = 14


# ============================================================
# 7. АУДИО
# ============================================================

USE_AUDIO = False
AUDIO_VOLUME = 0.5


# ============================================================
# 8. ШРИФТЫ
# ============================================================

FONT_PATHS = [
    Path("C:/Windows/Fonts/arial.ttf"),
    Path("C:/Windows/Fonts/calibri.ttf"),
    Path("C:/Windows/Fonts/tahoma.ttf"),
]


# ============================================================
# 9. ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ============================================================

def get_font_path():
    for font_path in FONT_PATHS:
        if font_path.exists():
            return str(font_path)

    raise FileNotFoundError(
        "Не найден шрифт Arial/Calibri/Tahoma в C:/Windows/Fonts"
    )


def clamp(value, min_value, max_value):
    return max(min_value, min(value, max_value))


def cover_resize_image(img, target_w, target_h):
    source_w, source_h = img.size
    scale = max(target_w / source_w, target_h / source_h)

    new_w = math.ceil(source_w * scale)
    new_h = math.ceil(source_h * scale)

    img = img.resize((new_w, new_h), Image.LANCZOS)

    left = (new_w - target_w) // 2
    top = (new_h - target_h) // 2

    return img.crop((left, top, left + target_w, top + target_h))


def create_base_background():
    if BACKGROUND_MODE == "image":
        if not BACKGROUND_IMAGE_PATH.exists():
            raise FileNotFoundError(
                f"Не найдена картинка фона: {BACKGROUND_IMAGE_PATH}"
            )

        img = Image.open(BACKGROUND_IMAGE_PATH).convert("RGB")
        img = cover_resize_image(img, VIDEO_W, VIDEO_H)

        img = ImageEnhance.Brightness(img).enhance(BACKGROUND_IMAGE_BRIGHTNESS)
        img = ImageEnhance.Contrast(img).enhance(BACKGROUND_IMAGE_CONTRAST)

    else:
        img = Image.new("RGB", (VIDEO_W, VIDEO_H), BACKGROUND_COLOR)

    if DARK_OVERLAY_OPACITY > 0:
        overlay = Image.new("RGB", (VIDEO_W, VIDEO_H), (0, 0, 0))
        img = Image.blend(img, overlay, DARK_OVERLAY_OPACITY)

    return img.convert("RGBA")


def draw_dashed_rectangle(draw, xy, color, width=4, dash=18, gap=12):
    x1, y1, x2, y2 = xy

    x = x1
    while x < x2:
        draw.line((x, y1, min(x + dash, x2), y1), fill=color, width=width)
        draw.line((x, y2, min(x + dash, x2), y2), fill=color, width=width)
        x += dash + gap

    y = y1
    while y < y2:
        draw.line((x1, y, x1, min(y + dash, y2)), fill=color, width=width)
        draw.line((x2, y, x2, min(y + dash, y2)), fill=color, width=width)
        y += dash + gap


def wrap_text_by_pixels(draw, text, font, max_width):
    result_lines = []

    for paragraph in text.splitlines():
        paragraph = paragraph.strip()

        if not paragraph:
            result_lines.append("")
            continue

        words = paragraph.split()
        current_line = ""

        for word in words:
            test_line = word if not current_line else current_line + " " + word
            bbox = draw.textbbox(
                (0, 0),
                test_line,
                font=font,
                stroke_width=TEXT_STROKE_WIDTH,
            )
            test_width = bbox[2] - bbox[0]

            if test_width <= max_width:
                current_line = test_line
            else:
                if current_line:
                    result_lines.append(current_line)
                current_line = word

        if current_line:
            result_lines.append(current_line)

    return result_lines


def get_line_metrics(draw, line, font):
    if not line:
        return {
            "bbox": (0, 0, 0, int(font.size * 0.55)),
            "width": 0,
            "height": int(font.size * 0.55),
        }

    bbox = draw.textbbox(
        (0, 0),
        line,
        font=font,
        stroke_width=TEXT_STROKE_WIDTH,
    )

    return {
        "bbox": bbox,
        "width": bbox[2] - bbox[0],
        "height": bbox[3] - bbox[1],
    }


def get_lines_layout(draw, lines, font):
    metrics = []
    total_height = 0

    for index, line in enumerate(lines):
        item = get_line_metrics(draw, line, font)
        metrics.append(item)
        total_height += item["height"]

        if index < len(lines) - 1:
            total_height += TEXT_LINE_GAP

    return metrics, total_height


def split_lines_to_pages(lines, max_lines):
    pages = []
    current = []

    for line in lines:
        current.append(line)

        if len(current) >= max_lines:
            pages.append(current)
            current = []

    if current:
        pages.append(current)

    return pages


def draw_text_lines_in_box(base_img, lines, font, top_y=None, center=True, opacity=255):
    box_w = TEXT_BOX_W
    box_h = TEXT_BOX_H

    box_layer = Image.new("RGBA", (box_w, box_h), (0, 0, 0, 0))
    box_draw = ImageDraw.Draw(box_layer)

    metrics, total_text_height = get_lines_layout(box_draw, lines, font)

    if center:
        current_y = (box_h - total_text_height) / 2
    else:
        current_y = top_y if top_y is not None else TEXT_PADDING_Y

    for line, item in zip(lines, metrics):
        if line:
            bbox = item["bbox"]
            line_w = item["width"]
            line_h = item["height"]

            x = (box_w - line_w) / 2

            draw_x = x - bbox[0]
            draw_y = current_y - bbox[1]

            box_draw.text(
                (draw_x, draw_y),
                line,
                font=font,
                fill=(*TEXT_COLOR, opacity),
                stroke_width=TEXT_STROKE_WIDTH,
                stroke_fill=(*TEXT_STROKE_COLOR, opacity),
            )

            current_y += line_h + TEXT_LINE_GAP
        else:
            current_y += item["height"] + TEXT_LINE_GAP

    base_img.alpha_composite(box_layer, (TEXT_BOX_X, TEXT_BOX_Y))


def draw_debug_layout(img, label_font):
    if not DEBUG_MODE:
        return

    draw = ImageDraw.Draw(img)

    if SHOW_FULL_CANVAS_FRAME:
        draw.rectangle(
            (0, 0, VIDEO_W - 1, VIDEO_H - 1),
            outline=FULL_CANVAS_FRAME_COLOR,
            width=4,
        )

    if SHOW_DEBUG_LABELS:
        draw.text(
            (24, 24),
            f"FULL CANVAS: {VIDEO_W}x{VIDEO_H}",
            font=label_font,
            fill=DEBUG_LABEL_COLOR,
        )

    if SHOW_SAFE_FRAMES:
        for margin, color, label in SAFE_FRAMES:
            x1 = margin
            y1 = margin
            x2 = VIDEO_W - margin
            y2 = VIDEO_H - margin

            draw.rectangle(
                (x1, y1, x2, y2),
                outline=color,
                width=5,
            )

            if SHOW_DEBUG_LABELS:
                draw.text(
                    (x1 + 12, y1 + 10),
                    label,
                    font=label_font,
                    fill=color,
                )

    if SHOW_TEXT_BOX_DEBUG:
        draw_dashed_rectangle(
            draw,
            (
                TEXT_BOX_X,
                TEXT_BOX_Y,
                TEXT_BOX_X + TEXT_BOX_W,
                TEXT_BOX_Y + TEXT_BOX_H,
            ),
            color=TEXT_BOX_DEBUG_COLOR,
            width=TEXT_BOX_DEBUG_WIDTH,
            dash=TEXT_BOX_DEBUG_DASH,
            gap=TEXT_BOX_DEBUG_GAP,
        )

        if SHOW_DEBUG_LABELS:
            draw.text(
                (TEXT_BOX_X + 12, TEXT_BOX_Y - 38),
                f"TEXT BOX: {TEXT_BOX_W}x{TEXT_BOX_H}",
                font=label_font,
                fill=TEXT_BOX_DEBUG_COLOR,
            )


def draw_page_number(img, page_index, total_pages, label_font):
    if not SHOW_PAGE_NUMBER:
        return

    draw = ImageDraw.Draw(img)
    text = f"{page_index + 1} / {total_pages}"

    bbox = draw.textbbox((0, 0), text, font=label_font)
    text_w = bbox[2] - bbox[0]

    x = (VIDEO_W - text_w) / 2
    y = TEXT_BOX_Y + TEXT_BOX_H + 34

    draw.text(
        (x, y),
        text,
        font=label_font,
        fill=(180, 180, 180),
    )


def load_project_text():
    if not TEXT_PATH.exists():
        raise FileNotFoundError(f"Не найден файл текста: {TEXT_PATH}")

    text = TEXT_PATH.read_text(encoding="utf-8").strip()

    if not text:
        raise ValueError("Файл input/texts/001.txt пустой.")

    return text


def prepare_text_data(text, text_font):
    temp_img = Image.new("RGBA", (VIDEO_W, VIDEO_H), (0, 0, 0, 0))
    temp_draw = ImageDraw.Draw(temp_img)

    max_text_width = TEXT_BOX_W - TEXT_PADDING_X * 2
    lines = wrap_text_by_pixels(temp_draw, text, text_font, max_text_width)
    metrics, total_text_height = get_lines_layout(temp_draw, lines, text_font)
    pages = split_lines_to_pages(lines, PAGE_MAX_LINES)

    return {
        "lines": lines,
        "metrics": metrics,
        "total_text_height": total_text_height,
        "pages": pages,
    }


def calculate_duration(text, text_data):
    if not AUTO_DURATION:
        return DURATION

    if TEXT_MODE == "scroll":
        distance = (
            TEXT_BOX_H
            + SCROLL_START_OFFSET
            + text_data["total_text_height"]
            + SCROLL_END_OFFSET
        )
        duration = distance / SCROLL_SPEED_PX_PER_SECOND
        return clamp(duration, MIN_DURATION, MAX_DURATION)

    if TEXT_MODE == "pages":
        page_count = max(1, len(text_data["pages"]))
        duration = page_count * PAGE_SECONDS
        return clamp(duration, MIN_DURATION, MAX_DURATION)

    if TEXT_MODE == "typewriter":
        duration = len(text) / TYPEWRITER_CHARS_PER_SECOND
        duration += TYPEWRITER_HOLD_AFTER_FINISH
        return clamp(duration, MIN_DURATION, MAX_DURATION)

    return clamp(DURATION, MIN_DURATION, MAX_DURATION)


# ============================================================
# 10. РЕНДЕР КАДРА
# ============================================================

def build_frame_renderer(text, duration, text_font, label_font, text_data):
    base_background = create_base_background()

    def make_frame(t):
        img = base_background.copy()
        draw_debug_layout(img, label_font)

        if TEXT_MODE == "static":
            draw_text_lines_in_box(
                img,
                text_data["lines"],
                text_font,
                center=True,
            )

        elif TEXT_MODE == "pages":
            pages = text_data["pages"]
            total_pages = max(1, len(pages))

            page_index = int(t // PAGE_SECONDS)
            page_index = min(page_index, total_pages - 1)

            draw_text_lines_in_box(
                img,
                pages[page_index],
                text_font,
                center=True,
            )

            draw_page_number(img, page_index, total_pages, label_font)

        elif TEXT_MODE == "scroll":
            total_text_height = text_data["total_text_height"]

            start_y = TEXT_BOX_H + SCROLL_START_OFFSET
            end_y = -total_text_height - SCROLL_END_OFFSET

            progress = 0 if duration <= 0 else t / duration
            progress = clamp(progress, 0, 1)

            current_y = start_y + (end_y - start_y) * progress

            draw_text_lines_in_box(
                img,
                text_data["lines"],
                text_font,
                top_y=current_y,
                center=False,
            )

        elif TEXT_MODE == "typewriter":
            char_count = int(t * TYPEWRITER_CHARS_PER_SECOND)
            char_count = clamp(char_count, 0, len(text))

            visible_text = text[:char_count]

            if TYPEWRITER_SHOW_CURSOR and char_count < len(text):
                visible_text += TYPEWRITER_CURSOR

            temp_draw = ImageDraw.Draw(Image.new("RGBA", (VIDEO_W, VIDEO_H)))
            max_text_width = TEXT_BOX_W - TEXT_PADDING_X * 2
            visible_lines = wrap_text_by_pixels(
                temp_draw,
                visible_text,
                text_font,
                max_text_width,
            )

            draw_text_lines_in_box(
                img,
                visible_lines,
                text_font,
                center=True,
            )

        else:
            raise ValueError(
                f"Неизвестный TEXT_MODE: {TEXT_MODE}. "
                "Допустимо: static, pages, scroll, typewriter"
            )

        return np.array(img.convert("RGB"))

    return make_frame


# ============================================================
# 11. MAIN
# ============================================================

def main():
    start_time = time.perf_counter()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    text = load_project_text()

    font_path = get_font_path()
    text_font = ImageFont.truetype(font_path, TEXT_FONT_SIZE)
    label_font = ImageFont.truetype(font_path, DEBUG_LABEL_FONT_SIZE)

    text_data = prepare_text_data(text, text_font)
    duration = calculate_duration(text, text_data)

    print("uVideo / Video Factory")
    print("=" * 60)
    print(f"TEXT_MODE: {TEXT_MODE}")
    print(f"DEBUG_MODE: {DEBUG_MODE}")
    print(f"Duration: {duration:.2f} sec")
    print(f"FPS: {FPS}")
    print(f"Codec: {VIDEO_CODEC}")
    print(f"Bitrate: {VIDEO_BITRATE}")
    print(f"Output: {OUTPUT_VIDEO_PATH}")
    print("=" * 60)

    make_frame = build_frame_renderer(
        text=text,
        duration=duration,
        text_font=text_font,
        label_font=label_font,
        text_data=text_data,
    )

    # Сохраняем первый кадр как PNG для быстрой проверки.
    first_frame = Image.fromarray(make_frame(0))
    first_frame.save(OUTPUT_IMAGE_PATH, quality=95)

    clip = VideoClip(
        frame_function=make_frame,
        duration=duration,
    )

    if USE_AUDIO:
        if not AUDIO_PATH.exists():
            raise FileNotFoundError(f"Не найден аудиофайл: {AUDIO_PATH}")

        audio = AudioFileClip(str(AUDIO_PATH))

        if audio.duration > duration:
            audio = audio.subclipped(0, duration)

        if hasattr(audio, "with_volume_scaled"):
            audio = audio.with_volume_scaled(AUDIO_VOLUME)

        clip = clip.with_audio(audio)

    clip.write_videofile(
        str(OUTPUT_VIDEO_PATH),
        fps=FPS,
        codec=VIDEO_CODEC,
        bitrate=VIDEO_BITRATE,
        audio=USE_AUDIO,
    )

    end_time = time.perf_counter()

    print()
    print("ГОТОВО")
    print("=" * 60)
    print(f"PNG preview: {OUTPUT_IMAGE_PATH}")
    print(f"MP4 video:   {OUTPUT_VIDEO_PATH}")
    print(f"Render time: {end_time - start_time:.2f} sec")
    print("=" * 60)


if __name__ == "__main__":
    main()