import json

import pytest

import fake_server
from catalog import (
    catalog_json,
    fetch_all,
    get_api_key,
    main,
    mask,
    parse_page,
    to_rows,
)


def test_parse_page_ok_and_last_page():
    assert parse_page('{"items": [1, 2], "next": 2}') == ([1, 2], 2)
    assert parse_page('{"items": [], "next": null}') == ([], None)


@pytest.mark.parametrize(
    "bad",
    [
        '{"items": {}, "next": 1}',  # items is not a list
        '{"items": []}',  # next is missing
        "not json",
        "[1]",
    ],
)
def test_parse_page_bad_raises_value_error(bad):
    with pytest.raises(ValueError):
        parse_page(bad)


def test_fetch_all_collects_every_page():
    items = fetch_all(fake_server.server)
    assert len(items) == 7


def test_fetch_all_ceiling_and_loop():
    endless = lambda p: json.dumps({"items": [], "next": p + 1})
    with pytest.raises(RuntimeError):
        fetch_all(endless, max_pages=3)
    looping = lambda p: json.dumps({"items": [], "next": 1})
    with pytest.raises(RuntimeError, match="page loop"):
        fetch_all(looping)


def test_to_rows_filters_and_sorts():
    items = [
        {"id": 2, "title": "b", "price": 5},
        {"id": 1, "title": "a", "price": 3},
        {"id": "3", "title": "x", "price": 1},
        {"id": 4, "title": "", "price": 1},
        {"id": 5, "title": "y"},
    ]
    assert to_rows(items) == ([(1, "a", 3), (2, "b", 5)], 3)


def test_catalog_json_persian_and_sorted():
    out = catalog_json([(1, "کتاب", 100)], 2)
    assert "کتاب" in out
    assert out == (
        '{"books": [{"id": 1, "price": 100, "title": "کتاب"}], '
        '"count": 1, "skipped": 2}'
    )


def test_key_helpers():
    assert get_api_key({}, "K") is None
    assert mask("demo-key-0001") == "*********0001"
    assert mask("abc") == "***"


def test_end_to_end_from_fake_server_to_json(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    main({})
    assert "missing BOOKS_API_KEY" in capsys.readouterr().out
    assert not (tmp_path / "catalog.json").exists()

    main({"BOOKS_API_KEY": "demo-key-0001"})
    out = capsys.readouterr().out
    assert "using key *********0001" in out and "demo-key" not in out
    data = json.loads((tmp_path / "catalog.json").read_text(encoding="utf-8"))
    assert data["count"] + data["skipped"] == 7
    assert (data["count"], data["skipped"]) == (5, 2)
