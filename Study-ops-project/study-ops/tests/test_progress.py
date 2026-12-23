from pathlib import Path

import pytest

from study_ops.errors import StateError
from study_ops.importer import import_deck
from study_ops.leitner import review, stats
from study_ops.models import make_card
from study_ops.progress import card_id, sync_deck
from study_ops.storage import load_state, save_state

DECKS = Path(__file__).resolve().parents[1] / "decks"


def deck(*fronts):
    return [make_card(front, "x") for front in fronts]


def test_card_id_unifies_arabic_letters_and_case():
    arabic = make_card("\u0643\u062a\u0627\u0628  Python", "x")
    persian = make_card("\u06a9\u062a\u0627\u0628 python", "x")

    assert card_id(arabic) == card_id(persian)


def test_sync_adds_new_cards_in_deck_order():
    progress, added = sync_deck({}, deck("b", "a", "c"), 5)

    assert added == ["b", "a", "c"]
    assert progress["a"] == {"id": "a", "box": 1, "due": 5}


def test_sync_keeps_old_cards_and_does_not_change_input():
    old = {"a": {"id": "a", "box": 3, "due": 9}}

    progress, added = sync_deck(old, deck("a", "b"), 5)

    assert added == ["b"]
    assert progress["a"] == {"id": "a", "box": 3, "due": 9}
    assert list(old) == ["a"]


def test_sync_limit_adds_rest_on_next_sync():
    cards = deck("a", "b", "c")

    progress, added = sync_deck({}, cards, 1, limit=2)
    assert added == ["a", "b"]

    progress, added = sync_deck(progress, cards, 2, limit=2)
    assert added == ["c"]


def test_sync_old_key_moves_with_its_progress():
    old = {
        "\u0643\u062a\u0627\u0628 python": {
            "id": "\u0643\u062a\u0627\u0628 python",
            "box": 4,
            "due": 18,
        }
    }
    cards = deck("\u06a9\u062a\u0627\u0628 Python")

    progress, added = sync_deck(old, cards, 10, limit=0)

    key = "\u06a9\u062a\u0627\u0628 python"
    assert added == []
    assert progress == {key: {"id": key, "box": 4, "due": 18}}
    assert (
        old["\u0643\u062a\u0627\u0628 python"]["id"]
        == "\u0643\u062a\u0627\u0628 python"
    )


def test_save_then_load_gives_same_progress(tmp_path):
    path = str(tmp_path / "state.json")
    progress, _ = sync_deck({}, deck("\u06a9\u062a\u0627\u0628", "a"), 1)

    save_state(path, progress)

    assert load_state(path) == progress
    assert "\u06a9\u062a\u0627\u0628" in Path(path).read_text(encoding="utf-8")
    assert not Path(path + ".tmp").exists()


def test_load_missing_file_gives_empty_progress(tmp_path):
    assert load_state(str(tmp_path / "none.json")) == {}


def test_load_broken_json_raises_state_error(tmp_path):
    path = tmp_path / "state.json"
    path.write_text('{"version": 1, "cards": [', encoding="utf-8")

    with pytest.raises(StateError, match="state file is corrupted"):
        load_state(str(path))


def test_load_unknown_version_raises_state_error(tmp_path):
    path = tmp_path / "state.json"
    path.write_text('{"version": 2, "cards": []}', encoding="utf-8")

    with pytest.raises(StateError, match="unknown state version: 2"):
        load_state(str(path))


def test_full_round(tmp_path):
    text = (DECKS / "my-deck.csv").read_text(encoding="utf-8-sig")
    cards, errors = import_deck(text)
    assert errors == []

    progress, added = sync_deck({}, cards, 1)
    assert len(added) == len(cards)

    for key in added[:3]:
        progress[key] = review(progress[key], True, 1)

    path = str(tmp_path / "state.json")
    save_state(path, progress)
    assert load_state(path) == progress

    cards2 = cards + deck("new card")
    progress2, added2 = sync_deck(load_state(path), cards2, 2)

    assert added2 == ["new card"]
    assert progress2["new card"]["box"] == 1
    for key, card in progress.items():
        assert progress2[key] == card

    counts = stats(list(progress2.values()))
    assert sum(counts.values()) == len(cards) + 1
