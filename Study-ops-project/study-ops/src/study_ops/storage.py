import json
import os

from study_ops.errors import StateError


def save_state(path, progress):
    cards = {
        key: {"box": progress[key]["box"], "due": progress[key]["due"]}
        for key in sorted(progress)
    }
    tmp = f"{path}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump({"version": 2, "cards": cards}, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path)


def load_state(path):
    broken = f"state file is corrupted: {path}"
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        return {}
    except ValueError as e:
        raise StateError(broken) from e

    if not isinstance(data, dict) or "version" not in data:
        raise StateError(broken)

    version = data["version"]
    if version not in (1, 2):
        raise StateError(f"unknown state version: {version}")

    cards = data.get("cards")
    if not isinstance(cards, list if version == 1 else dict):
        raise StateError(broken)

    try:
        if version == 1:
            items = [(card["id"], card) for card in cards]
        else:
            items = cards.items()
        return {
            key: {"id": key, "box": card["box"], "due": card["due"]}
            for key, card in items
        }
    except (KeyError, TypeError) as e:
        raise StateError(broken) from e
