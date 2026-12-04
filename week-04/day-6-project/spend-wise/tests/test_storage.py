import json

import pytest

from spend_wise.errors import StorageError
from spend_wise.storage import (
    load_budget,
    load_expenses,
    load_json,
    save_budget,
    save_expenses,
    save_json,
)


def test_load_missing_expenses(tmp_path):
    env = {"SPENDWISE_HOME": str(tmp_path)}
    assert load_expenses(env) == []


def test_load_missing_budget(tmp_path):
    env = {"SPENDWISE_HOME": str(tmp_path)}
    assert load_budget(env) == {}


def test_save_and_load_expenses(tmp_path):
    env = {"SPENDWISE_HOME": str(tmp_path)}
    expenses = [{"id": 1, "amount": 200000, "category": "food"}]

    save_expenses(expenses, env)

    assert load_expenses(env) == expenses


def test_save_and_load_budget(tmp_path):
    env = {"SPENDWISE_HOME": str(tmp_path)}
    budget = {"food": 1000000, "rent": 5000000}

    save_budget(budget, env)

    assert load_budget(env) == budget


def test_load_valid_json(tmp_path):
    path = tmp_path / "data.json"
    path.write_text('{"food": 100}', encoding="utf-8")

    assert load_json(path, {}) == {"food": 100}


def test_load_corrupted_json(tmp_path):
    env = {"SPENDWISE_HOME": str(tmp_path)}
    path = tmp_path / "expenses.json"
    path.write_text("{invalid json", encoding="utf-8")

    with pytest.raises(StorageError):
        load_expenses(env)

    backup = path.with_suffix(".json.bak")
    assert backup.exists()
    assert backup.read_text(encoding="utf-8") == "{invalid json"


def test_save_json_creates_directory(tmp_path):
    path = tmp_path / "new_folder" / "data.json"

    save_json(path, {"amount": 100})

    assert json.loads(path.read_text(encoding="utf-8")) == {
        "amount": 100
    }


def test_save_json_preserves_unicode(tmp_path):
    path = tmp_path / "data.json"

    save_json(path, {"note": "خرید نان"})

    assert "خرید نان" in path.read_text(encoding="utf-8")


def test_save_json_invalid_data(tmp_path):
    path = tmp_path / "data.json"

    with pytest.raises(StorageError):
        save_json(path, {"value": object()})

    assert not path.exists()
    assert list(tmp_path.iterdir()) == []


def test_atomic_write_leaves_no_temp_file(tmp_path):
    path = tmp_path / "data.json"

    save_json(path, {"amount": 500})

    files = list(tmp_path.iterdir())

    assert path.exists()
    assert files == [path]