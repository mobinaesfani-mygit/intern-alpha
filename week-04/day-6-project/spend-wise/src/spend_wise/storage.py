import json
import os
import shutil
import tempfile
from pathlib import Path

from spend_wise.config import budget_file, expenses_file
from spend_wise.errors import StorageError


def load_json(path, default):
    path = Path(path)

    if not path.exists():
        return default

    try:
        with path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except json.JSONDecodeError as exc:
        backup = path.with_suffix(path.suffix + ".bak")

        try:
            shutil.copy2(path, backup)
        except OSError as backup_error:
            raise StorageError(
                f"Could not back up corrupted file: {path}"
            ) from backup_error

        raise StorageError(
            f"Invalid JSON in {path}. Backup created at {backup}"
        ) from exc

    except OSError as exc:
        raise StorageError(f"Could not read {path}") from exc


def save_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as file:
            temp_path = Path(file.name)
            json.dump(data, file, ensure_ascii=False, indent=2)
            file.flush()
            os.fsync(file.fileno())

        os.replace(temp_path, path)

    except (OSError, TypeError, ValueError) as exc:
        raise StorageError(f"Could not save {path}") from exc

    finally:
        if temp_path is not None and temp_path.exists():
            temp_path.unlink()


def load_expenses(env=None):
    return load_json(expenses_file(env), [])


def save_expenses(expenses, env=None):
    save_json(expenses_file(env), expenses)


def load_budget(env=None):
    return load_json(budget_file(env), {})


def save_budget(budget, env=None):
    save_json(budget_file(env), budget)
