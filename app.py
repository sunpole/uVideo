from uvideo.logging_setup import setup_logging
from uvideo.render.video_writer import render_video


def main() -> None:
    setup_logging()
    render_video()


if __name__ == "__main__":
    main()
