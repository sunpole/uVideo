Ты — профессиональный Python-разработчик и технический архитектор.

Проект:
uVideo / Video Factory

Путь проекта:
C:\!CODE_CLUB\new 2026\008_uVideo

Контекст:
Это локальный Python-проект для генерации вертикальных видео 1080×1920 из текста.
Текущий рабочий файл app.py уже умеет:
- читать input/texts/001.txt;
- создавать видео через MoviePy/Pillow;
- выводить текст в режимах static / pages / scroll / typewriter;
- рисовать debug safe-zone рамки;
- рисовать пунктирную рамку текстового поля;
- сохранять preview PNG;
- сохранять MP4;
- использовать libx264;
- работать на Python 3.13.14.

Рабочее окружение:
Python 3.13.14
MoviePy 2.2.1
NumPy 2.2.6
Pillow 11.3.0
python-dotenv 1.2.2
FFmpeg 8.1.2
Кодек по умолчанию: libx264
NVENC не использовать.

requirements.txt уже должен быть таким:
moviepy==2.2.1
numpy==2.2.6
pillow==11.3.0
python-dotenv==1.2.2

Главная задача:
Аккуратно разбить текущий длинный app.py на модульную архитектуру минимум из 15 файлов, лучше 20+ файлов, сохранив текущее поведение проекта.

ВАЖНО:
1. Не ломай рабочую функциональность.
2. Не удаляй текущий app.py без резервной копии.
3. Сначала сохрани текущий app.py как:
   app_v0_3_monolith_backup.py
4. Новый app.py должен стать короткой точкой входа.
5. Вся основная логика должна уйти в пакет uvideo/.
6. Не используй старый импорт MoviePy:
   from moviepy.editor import *
7. Используй только актуальный стиль MoviePy v2:
   from moviepy import ...
   with_duration()
   with_audio()
   subclipped()
   resized()
   cropped()
8. Не добавляй новых тяжёлых зависимостей.
9. Не добавляй GUI.
10. Не добавляй автопубликацию.
11. Не используй h264_nvenc.
12. Не меняй визуальное поведение по умолчанию без необходимости.
13. Все изменения должны быть понятны, аккуратны и документированы.

Нужно создать структуру:

uvideo/
  __init__.py
  config.py
  constants.py
  paths.py
  logging_setup.py
  exceptions.py

  io/
    __init__.py
    text_loader.py
    file_utils.py

  fonts/
    __init__.py
    font_loader.py

  graphics/
    __init__.py
    background.py
    debug_layout.py
    draw_utils.py
    text_wrap.py
    text_draw.py

  text_modes/
    __init__.py
    static_mode.py
    pages_mode.py
    scroll_mode.py
    typewriter_mode.py

  render/
    __init__.py
    duration.py
    frame_renderer.py
    video_writer.py

  audio/
    __init__.py
    audio_loader.py

Также создать/обновить документацию:

docs/FILE_MAP.md
docs/PROJECT_STATE.md
docs/MIGRATION_REPORT.md

Требования к модулям:

1. uvideo/config.py
Все главные настройки проекта:
- VIDEO_W
- VIDEO_H
- AUTO_DURATION
- DURATION
- MIN_DURATION
- MAX_DURATION
- FPS
- VIDEO_CODEC
- VIDEO_BITRATE
- TEXT_MODE
- PAGE_MAX_LINES
- PAGE_SECONDS
- SHOW_PAGE_NUMBER
- SCROLL_SPEED_PX_PER_SECOND
- SCROLL_START_OFFSET
- SCROLL_END_OFFSET
- TYPEWRITER_CHARS_PER_SECOND
- TYPEWRITER_HOLD_AFTER_FINISH
- TYPEWRITER_SHOW_CURSOR
- TYPEWRITER_CURSOR
- BACKGROUND_MODE
- BACKGROUND_COLOR
- BACKGROUND_IMAGE_BRIGHTNESS
- BACKGROUND_IMAGE_CONTRAST
- DARK_OVERLAY_OPACITY
- TEXT_BOX_X
- TEXT_BOX_Y
- TEXT_BOX_W
- TEXT_BOX_H
- TEXT_PADDING_X
- TEXT_PADDING_Y
- TEXT_FONT_SIZE
- TEXT_LINE_GAP
- TEXT_COLOR
- TEXT_STROKE_COLOR
- TEXT_STROKE_WIDTH
- DEBUG_MODE
- SHOW_SAFE_FRAMES
- SHOW_FULL_CANVAS_FRAME
- SHOW_TEXT_BOX_DEBUG
- SHOW_DEBUG_LABELS
- SAFE_FRAMES
- USE_AUDIO
- AUDIO_VOLUME

2. uvideo/paths.py
Все пути проекта:
- PROJECT_DIR
- TEXT_PATH
- OUTPUT_DIR
- OUTPUT_IMAGE_PATH
- OUTPUT_VIDEO_PATH
- BACKGROUND_IMAGE_PATH
- AUDIO_PATH
- LOGS_DIR
- RENDER_LOG_PATH

3. uvideo/logging_setup.py
Настроить профессиональное логирование:
- лог в консоль;
- лог в logs/render.log;
- RotatingFileHandler;
- формат: дата, уровень, модуль, сообщение;
- функция setup_logging();
- в модулях использовать logging.getLogger(__name__).

4. uvideo/exceptions.py
Кастомные исключения:
- UVideoError
- ConfigError
- AssetNotFoundError
- RenderError

5. uvideo/io/text_loader.py
Функция загрузки текста:
- load_project_text()
- проверка, что файл существует;
- проверка, что текст не пустой;
- utf-8.

6. uvideo/fonts/font_loader.py
Поиск шрифта:
- get_font_path()
- get_text_font()
- get_label_font()
- использовать Arial/Calibri/Tahoma из C:/Windows/Fonts.

7. uvideo/graphics/background.py
Фон:
- create_base_background()
- cover_resize_image()
- поддержка BACKGROUND_MODE = "color" и "image";
- яркость/контраст для картинки;
- затемнение через DARK_OVERLAY_OPACITY.

8. uvideo/graphics/draw_utils.py
Служебное рисование:
- draw_dashed_rectangle()
- clamp()
- возможно другие мелкие функции.

9. uvideo/graphics/text_wrap.py
Перенос текста:
- wrap_text_by_pixels()
- get_line_metrics()
- get_lines_layout()
- split_lines_to_pages()

10. uvideo/graphics/text_draw.py
Отрисовка текста:
- draw_text_lines_in_box()
- draw_page_number()

11. uvideo/graphics/debug_layout.py
Debug-разметка:
- draw_debug_layout()
- safe-zone рамки;
- рамка холста;
- пунктирная рамка текстового поля;
- подписи.

12. uvideo/text_modes/static_mode.py
Рендер static:
- render_static_text()

13. uvideo/text_modes/pages_mode.py
Рендер pages:
- render_pages_text()

14. uvideo/text_modes/scroll_mode.py
Рендер scroll:
- render_scroll_text()

15. uvideo/text_modes/typewriter_mode.py
Рендер typewriter:
- render_typewriter_text()

16. uvideo/render/duration.py
Расчёт длительности:
- calculate_duration()
- учитывать TEXT_MODE.

17. uvideo/render/frame_renderer.py
Сборка кадра:
- build_frame_renderer()
- выбирает нужный text mode;
- возвращает make_frame(t).

18. uvideo/audio/audio_loader.py
Загрузка аудио:
- apply_audio_if_enabled()
- если USE_AUDIO = False, ничего не делает;
- если аудио включено, проверяет AUDIO_PATH.

19. uvideo/render/video_writer.py
Главный рендер:
- render_video()
- создаёт output;
- загружает текст;
- готовит шрифты;
- готовит text_data;
- рассчитывает duration;
- создаёт make_frame;
- сохраняет preview PNG;
- пишет MP4;
- пишет логи;
- выводит итог.

20. app.py
Должен стать коротким:

from uvideo.logging_setup import setup_logging
from uvideo.render.video_writer import render_video

def main():
    setup_logging()
    render_video()

if __name__ == "__main__":
    main()

Нужно также:
- добавить понятные docstring в важные функции;
- добавить type hints там, где это не усложняет код;
- не переусложнять архитектуру;
- не делать классы там, где достаточно функций;
- не менять текущие настройки по умолчанию;
- сохранить текущий визуальный результат.

Проверки после рефакторинга:
1. Запустить:
   python -m compileall app.py uvideo

2. Запустить:
   python app.py

3. Проверить, что создаются:
   output/preview_frame.png
   output/uvideo_text_modes.mp4
   logs/render.log

4. Проверить импорт:
   python -c "from uvideo.render.video_writer import render_video; print('IMPORT OK')"

5. Проверить, что app.py короткий и не содержит большой логики.

Документация:

docs/FILE_MAP.md
Описать каждый файл и его назначение.

docs/MIGRATION_REPORT.md
Описать:
- что было сделано;
- какие файлы созданы;
- что вынесено из app.py;
- как запускать проект;
- какие проверки выполнены;
- какие проблемы обнаружены, если есть.

docs/PROJECT_STATE.md
Обновить текущее состояние:
- Python 3.13.14;
- NumPy 2.2.6;
- MoviePy 2.2.1;
- libx264;
- NVENC не используется;
- проект теперь модульный.

Финальный ответ после выполнения:
1. Кратко перечисли созданные/изменённые файлы.
2. Напиши команды проверки.
3. Укажи, прошли ли проверки.
4. Укажи, где лежит итоговое видео.
5. Укажи, где лежит лог.
6. Если что-то не получилось — честно напиши, что именно и почему.