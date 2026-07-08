# uVideo / Video Factory — текущее состояние

Дата фиксации: 2026-07-08

## Назначение

uVideo — локальный Python-проект для генерации вертикальных видео 1080x1920
из текста. Текущая версия берёт текст из `input/texts/001.txt`, рисует кадры
через Pillow, собирает MP4 через MoviePy v2/FFmpeg и сохраняет результат в
`output/`.

## Архитектура

Проект переведён из монолитного `app.py` в модульный пакет `uvideo/`.

- `app.py` — короткая точка входа.
- `app_v0_3_monolith_backup.py` — резервная копия рабочей монолитной версии.
- `uvideo/config.py` — все пользовательские настройки.
- `uvideo/paths.py` — пути проекта.
- `uvideo/render/video_writer.py` — главный сценарий рендера.

Baseline монолита сохранён как тег и релиз `v0.3.0`. Ветка
`feature/moduling` содержит модульный рефакторинг без намеренного изменения
визуального поведения.

## Окружение

- Python: 3.13.14
- MoviePy: 2.2.1
- NumPy: 2.2.6
- Pillow: 11.3.0
- python-dotenv: 1.2.2
- FFmpeg: 8.1.2
- Кодек: `libx264`
- NVENC: не используется

`requirements.txt`:

```txt
moviepy==2.2.1
numpy==2.2.6
pillow==11.3.0
python-dotenv==1.2.2
```

## Текущий запуск

```powershell
.\.venv\Scripts\python.exe app.py
```

Результаты:

- PNG preview: `output/preview_frame.png`
- MP4 video: `output/uvideo_text_modes.mp4`
- Render log: `logs/render.log`

## Проверки после модулинга

Выполнены команды:

```powershell
.\.venv\Scripts\python.exe -m compileall app.py uvideo
.\.venv\Scripts\python.exe -c "from uvideo.render.video_writer import render_video; print('IMPORT OK')"
.\.venv\Scripts\python.exe app.py
```

Результат:

- `compileall` — прошёл.
- Импорт `render_video` — прошёл.
- Полный рендер — прошёл.
- `app.py` — 7 строк, большой логики не содержит.
- Новый preview пиксельно идентичен baseline preview: `max_channel_diff=0`.
- Видео: 1080x1920, 24 fps, длительность около 17.21 сек.

## Лицензия

Проект опубликован как public source-available repository, но лицензия
proprietary: использование, копирование, распространение и коммерческая
эксплуатация без письменного разрешения правообладателя запрещены.
