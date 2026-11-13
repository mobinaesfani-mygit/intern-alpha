
import json
from pathlib import Path


def load_contacts(path: str | Path) -> list[dict]:
    """Load contacts from JSON; a missing file means an empty vault."""
    file_path = Path(path)
    if not file_path.exists():
        return []
    try:
        with file_path.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError) as error:
        raise ValueError(f"Could not read contacts file: {error}") from error

    if not isinstance(data, list):
        raise ValueError("contacts file must contain a JSON list")
    return data


def save_contacts(path: str | Path, contacts: list[dict]) -> None:
    """Save contacts as readable UTF-8 JSON."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as file:
        json.dump(contacts, file, ensure_ascii=False, indent=2)
        file.write("\n")
