# uVideo File Map

## Root

- `.gitignore` — исключает виртуальное окружение, output, runtime logs и архивы.
- `LICENSE.md` — proprietary/source-available лицензия.
- `README.md` — краткое описание проекта, установка и запуск.
- `requirements.txt` — зафиксированные Python-зависимости.
- `app.py` — короткая точка входа: настраивает логирование и запускает рендер.
- `app_v0_3_monolith_backup.py` — резервная копия монолитного `app.py` v0.3.0.
- `benchmark_encode.py` — отдельный скрипт проверки CPU/GPU энкодинга.

## Package `uvideo/`

- `uvideo/__init__.py` — метаданные пакета.
- `uvideo/config.py` — размеры видео, режимы текста, цвета, debug-настройки, аудио и кодек.
- `uvideo/constants.py` — поддерживаемые режимы, список системных шрифтов, кодировка.
- `uvideo/paths.py` — все основные пути проекта.
- `uvideo/logging_setup.py` — консольное логирование и `logs/render.log` через `RotatingFileHandler`.
- `uvideo/exceptions.py` — кастомные исключения проекта.

## Input/Output Helpers

- `uvideo/io/text_loader.py` — загрузка и проверка `input/texts/001.txt`.
- `uvideo/io/file_utils.py` — служебные файловые операции.

## Fonts

- `uvideo/fonts/font_loader.py` — поиск Arial/Calibri/Tahoma и загрузка шрифтов для текста/debug-label.

## Graphics

- `uvideo/graphics/background.py` — создание однотонного или image-фона.
- `uvideo/graphics/draw_utils.py` — `clamp()` и пунктирные прямоугольники.
- `uvideo/graphics/text_wrap.py` — перенос текста по пиксельной ширине и расчёт метрик строк.
- `uvideo/graphics/text_draw.py` — отрисовка текста в текстовом поле и номера страницы.
- `uvideo/graphics/debug_layout.py` — safe-zone рамки, рамка холста и debug-разметка.

## Text Modes

- `uvideo/text_modes/static_mode.py` — статичный текст по центру.
- `uvideo/text_modes/pages_mode.py` — постраничный текст.
- `uvideo/text_modes/scroll_mode.py` — вертикальная прокрутка текста.
- `uvideo/text_modes/typewriter_mode.py` — эффект печатной машинки.

## Render

- `uvideo/render/text_data.py` — подготовка wrapped lines, line metrics и pages.
- `uvideo/render/duration.py` — расчёт длительности с учётом `TEXT_MODE`.
- `uvideo/render/frame_renderer.py` — сборка `make_frame(t)` для MoviePy.
- `uvideo/render/video_writer.py` — главный pipeline: текст, шрифты, duration, preview PNG, MP4, лог.

## Audio

- `uvideo/audio/audio_loader.py` — подключение аудио при `USE_AUDIO=True`.

## Docs

- `docs/00_START_HERE.md` — стартовая документация проекта.
- `docs/01_CODEX_MODULING.md` — исходное техническое задание на модулинг.
- `docs/PROJECT_STATE.md` — актуальное состояние проекта.
- `docs/MIGRATION_REPORT.md` — отчёт о переносе из монолита в модули.
- `docs/FILE_MAP.md` — эта карта файлов.
