from pathlib import Path
import subprocess
import time

from PIL import Image, ImageDraw, ImageFont


# ============================================================
# uVideo / Video Factory
# benchmark_encode.py
# Проверка CPU vs NVIDIA NVENC
# ============================================================


PROJECT_DIR = Path(__file__).parent
OUTPUT_DIR = PROJECT_DIR / "output"

SOURCE_IMAGE_PATH = OUTPUT_DIR / "benchmark_source.png"

CPU_OUTPUT_PATH = OUTPUT_DIR / "benchmark_cpu_libx264.mp4"
GPU_OUTPUT_PATH = OUTPUT_DIR / "benchmark_gpu_h264_nvenc.mp4"


# ============================================================
# НАСТРОЙКИ ТЕСТА
# ============================================================

VIDEO_W = 1080
VIDEO_H = 1920

DURATION = 20
FPS = 30
BITRATE = "8000k"

FONT_PATH = Path("C:/Windows/Fonts/arial.ttf")


# ============================================================
# ВСПОМОГАТЕЛЬНЫЕ ФУНКЦИИ
# ============================================================

def run_command(command, title):
    print()
    print("=" * 70)
    print(title)
    print("=" * 70)
    print("Команда:")
    print(" ".join(command))
    print()

    start = time.perf_counter()

    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    end = time.perf_counter()
    elapsed = end - start

    if result.returncode != 0:
        print("ОШИБКА!")
        print()
        print(result.stderr)
        return False, elapsed

    print("УСПЕШНО")
    print(f"Время: {elapsed:.2f} сек.")
    return True, elapsed


def create_source_image():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    img = Image.new("RGB", (VIDEO_W, VIDEO_H), (10, 10, 10))
    draw = ImageDraw.Draw(img)

    if FONT_PATH.exists():
        title_font = ImageFont.truetype(str(FONT_PATH), 64)
        small_font = ImageFont.truetype(str(FONT_PATH), 34)
    else:
        title_font = ImageFont.load_default()
        small_font = ImageFont.load_default()

    # Цветные рамки safe-zone
    frames = [
        (50, (255, 0, 0), "50 px"),
        (100, (0, 255, 0), "100 px"),
        (150, (0, 180, 255), "150 px"),
        (200, (255, 0, 255), "200 px"),
    ]

    draw.rectangle((0, 0, VIDEO_W - 1, VIDEO_H - 1), outline=(130, 130, 130), width=4)

    for margin, color, label in frames:
        draw.rectangle(
            (margin, margin, VIDEO_W - margin, VIDEO_H - margin),
            outline=color,
            width=5,
        )
        draw.text((margin + 12, margin + 10), label, font=small_font, fill=color)

    text_lines = [
        "uVideo benchmark",
        "CPU libx264 vs GPU h264_nvenc",
        "1080x1920 / 30 FPS / 8000k",
        "NVIDIA NVENC test",
    ]

    y = 720
    for line in text_lines:
        bbox = draw.textbbox((0, 0), line, font=title_font)
        line_w = bbox[2] - bbox[0]
        x = (VIDEO_W - line_w) // 2

        draw.text(
            (x, y),
            line,
            font=title_font,
            fill=(255, 255, 255),
            stroke_width=2,
            stroke_fill=(0, 0, 0),
        )

        y += 95

    img.save(SOURCE_IMAGE_PATH, quality=95)
    print(f"Создана тестовая картинка: {SOURCE_IMAGE_PATH}")


def check_nvenc_available():
    command = [
        "ffmpeg",
        "-hide_banner",
        "-encoders",
    ]

    result = subprocess.run(
        command,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )

    output = result.stdout + result.stderr

    return "h264_nvenc" in output


def encode_cpu():
    command = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loop", "1",
        "-framerate", str(FPS),
        "-t", str(DURATION),
        "-i", str(SOURCE_IMAGE_PATH),
        "-c:v", "libx264",
        "-b:v", BITRATE,
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(CPU_OUTPUT_PATH),
    ]

    return run_command(command, "CPU ENCODE: libx264")


def encode_gpu():
    command = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-loop", "1",
        "-framerate", str(FPS),
        "-t", str(DURATION),
        "-i", str(SOURCE_IMAGE_PATH),
        "-c:v", "h264_nvenc",
        "-b:v", BITRATE,
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
        str(GPU_OUTPUT_PATH),
    ]

    return run_command(command, "GPU ENCODE: h264_nvenc")


def main():
    print("uVideo benchmark: CPU vs NVIDIA NVENC")
    print()

    create_source_image()

    nvenc_available = check_nvenc_available()

    if nvenc_available:
        print("FFmpeg видит h264_nvenc: ДА")
    else:
        print("FFmpeg видит h264_nvenc: НЕТ")
        print("GPU-тест будет пропущен.")

    cpu_ok, cpu_time = encode_cpu()

    gpu_ok = False
    gpu_time = 0

    if nvenc_available:
        gpu_ok, gpu_time = encode_gpu()

    print()
    print("=" * 70)
    print("ИТОГ")
    print("=" * 70)

    if cpu_ok:
        print(f"CPU libx264:     {cpu_time:.2f} сек. -> {CPU_OUTPUT_PATH}")
    else:
        print("CPU libx264:     ошибка")

    if gpu_ok:
        print(f"GPU h264_nvenc:  {gpu_time:.2f} сек. -> {GPU_OUTPUT_PATH}")
    else:
        print("GPU h264_nvenc:  ошибка или не поддерживается")

    if cpu_ok and gpu_ok:
        if gpu_time < cpu_time:
            speedup = cpu_time / gpu_time
            print()
            print(f"GPU быстрее примерно в {speedup:.2f} раза.")
        elif gpu_time > cpu_time:
            slowdown = gpu_time / cpu_time
            print()
            print(f"GPU медленнее примерно в {slowdown:.2f} раза.")
        else:
            print()
            print("CPU и GPU примерно одинаковы по времени.")

    print()
    print("Проверь визуально оба файла в папке output.")


if __name__ == "__main__":
    main()