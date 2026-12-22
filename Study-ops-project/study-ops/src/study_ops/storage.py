import json
import os

from study_ops.errors import StateError


def save_state(path, progress):
    data = {
        "version": 1,
        "cards": [progress[key] for key in sorted(progress)],
    }
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def load_state(path):
    if not os.path.exists(path):
        return {}

    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except ValueError, UnicodeDecodeError:
        raise StateError(f"state file is corrupted: {path}") from None

    if not isinstance(data, dict):
        raise StateError(f"state file is corrupted: {path}")

    version = data.get("version")
    if version != 1:
        raise StateError(f"unknown state version: {version}")

    try:
        return {card["id"]: card for card in data["cards"]}
    except KeyError, TypeError:
        raise StateError(f"state file is corrupted: {path}") from None
