import json

import pytest

from storage import load_contacts, save_contacts


def test_load_missing_file_returns_empty(tmp_path):
    assert load_contacts(tmp_path / "missing.json") == []


def test_save_and_load_round_trip(tmp_path):
    path = tmp_path / "contacts.json"
    contacts = [{"id": 1, "name": "مینا", "tags": ["دوست"]}]
    save_contacts(path, contacts)
    assert load_contacts(path) == contacts


def test_save_creates_parent_directory(tmp_path):
    path = tmp_path / "data" / "contacts.json"
    save_contacts(path, [])
    assert path.exists()


def test_load_invalid_json_raises_value_error(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{bad json", encoding="utf-8")
    with pytest.raises(ValueError):
        load_contacts(path)


def test_load_non_list_json_raises_value_error(tmp_path):
    path = tmp_path / "object.json"
    path.write_text(json.dumps({"id": 1}), encoding="utf-8")
    with pytest.raises(ValueError):
        load_contacts(path)
