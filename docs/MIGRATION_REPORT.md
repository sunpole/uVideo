# uVideo Migration Report

Дата: 2026-07-08

## Что сделано

- Текущий монолитный `app.py` сохранён как `app_v0_3_monolith_backup.py`.
- Новый `app.py` сокращён до точки входа: `setup_logging()` и `render_video()`.
- Основная логика перенесена в пакет `uvideo/`.
- Ветка `feature/moduling` подготовлена как модульный рефакторинг baseline
  `v0.3.0` без намеренного изменения визуального поведения.
- Добавлено логирование в консоль и `logs/render.log`.
- Добавлены кастомные исключения проекта.
- Добавлена документация `docs/FILE_MAP.md` и обновлён `docs/PROJECT_STATE.md`.

## Что вынесено из `app.py`

- Настройки проекта — в `uvideo/config.py`.
- Пути проекта — в `uvideo/paths.py`.
- Загрузка текста — в `uvideo/io/text_loader.py`.
- Загрузка шрифтов — в `uvideo/fonts/font_loader.py`.
- Фон, debug-разметка, перенос и отрисовка текста — в `uvideo/graphics/`.
- Режимы `static`, `pages`, `scroll`, `typewriter` — в `uvideo/text_modes/`.
- Расчёт длительности, подготовка text data, сборка кадров и запись видео — в `uvideo/render/`.
- Подключение аудио — в `uvideo/audio/audio_loader.py`.

## Как запускать

```powershell
.\.venv\Scripts\python.exe app.py
```

Программный импорт:

```powershell
.\.venv\Scripts\python.exe -c "from uvideo.render.video_writer import render_video; print('IMPORT OK')"
```

## Выполненные проверки

```powershell
.\.venv\Scripts\python.exe -m compileall app.py uvideo
.\.venv\Scripts\python.exe -c "from uvideo.render.video_writer import render_video; print('IMPORT OK')"
.\.venv\Scripts\python.exe app.py
```

Результат:

- Компиляция Python-файлов прошла.
- Импорт `render_video` прошёл.
- Полный MP4-рендер прошёл.
- Созданы `output/preview_frame.png`, `output/uvideo_text_modes.mp4`, `logs/render.log`.
- `output/preview_frame.png` пиксельно совпал с baseline `output/baseline_v0_3_0_preview_frame.png`.
- `ffprobe` подтвердил видео 1080x1920, 24 fps.

## Обнаруженные проблемы

- Блокирующих проблем не обнаружено.
- Runtime-артефакты `output/`, `logs/*.log` и ZIP-архивы намеренно не коммитятся.
- NVENC не используется: рабочий кодек остаётся `libx264`.
