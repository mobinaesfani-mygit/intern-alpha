from pathlib import Path

import pytest

from study_ops.importer import export_deck, import_deck

DECKS = Path(__file__).resolve().parents[1] / "decks"


def read(name):
    return (DECKS / name).read_text(encoding="utf-8-sig")


def test_my_deck_has_no_errors():
    cards, errors = import_deck(read("my-deck.csv"))

    assert errors == []
    assert len(cards) >= 30
    assert sum(c["kind"] == "number" for c in cards) >= 5
    assert sum(len(c["answers"]) > 1 for c in cards) >= 5


def test_bad_line_does_not_stop_import():
    cards, errors = import_deck("front,back\na,1\nb\nA,2\nc,3\n")

    assert [c["front"] for c in cards] == ["a", "c"]
    assert errors == [(3, "expected 2 or 3 columns"), (4, "duplicate of line 2")]


def test_export_then_import_gives_same_cards():
    cards, _ = import_deck(read("my-deck.csv"))

    assert import_deck(export_deck(cards)) == (cards, [])


def test_lone_carriage_return_does_not_crash():
    cards, errors = import_deck("front,back\na,1\rb,2\n")

    assert [c["front"] for c in cards] == ["a", "b"]
    assert errors == []


@pytest.mark.parametrize("bad", ["nan", "inf", "-inf"])
def test_number_must_be_finite(bad):
    cards, errors = import_deck(f"front,back,kind\nq,{bad},number\n")

    assert cards == []
    assert errors == [(2, f"not a finite number: {bad}")]
