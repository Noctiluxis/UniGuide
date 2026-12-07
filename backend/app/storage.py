
import json
from pathlib import Path


def save_chunks(chunks: list[dict], file_path: Path) -> None:
    """Save document chunks and their embeddings as JSON."""

    file_path.parent.mkdir(parents=True, exist_ok=True)

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(chunks, file)


def load_chunks(file_path: Path) -> list[dict]:
    """Load previously saved document chunks and embeddings."""

    if not file_path.is_file():
        raise FileNotFoundError(
            f"Stored chunks not found: {file_path}"
        )

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)
