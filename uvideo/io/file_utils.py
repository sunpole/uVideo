from pathlib import Path


def ensure_directory(path: Path) -> None:
    """Create a directory and its parents when they do not exist."""
    path.mkdir(parents=True, exist_ok=True)
