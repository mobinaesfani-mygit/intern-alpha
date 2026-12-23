from pathlib import Path

from study_ops.importer import import_deck
from study_ops.leitner import due_today, new_card, plan
from study_ops.progress import card_id, sync_deck
from study_ops.session import run_session
from study_ops.stats import session_summary
from study_ops.storage import load_state, save_state

DECK = Path(__file__).resolve().parents[1] / "decks" / "my-deck.csv"


def test_plan_takes_lowest_box_first_up_to_limit():
    cards = [
        {"id": "c", "box": 3, "due": 1},
        {"id": "b", "box": 1, "due": 5},
        new_card("a", 5),
        {"id": "later", "box": 1, "due": 9},
    ]

    assert plan(cards, 5, 2) == ["a", "b"]
    assert plan(cards, 5, 10) == ["a", "b", "c"]
    assert plan(cards, 5, 0) == []


def test_one_full_day(tmp_path):
    today = 100
    deck, errors = import_deck(DECK.read_text(encoding="utf-8-sig"))
    assert errors == []

    cards = {card_id(card): card for card in deck}
    progress, _ = sync_deck({}, deck, today)
    session_ids = plan(list(progress.values()), today, 20)

    # first two: wrong then right; third: wrong twice; the rest: right
    answers = {key: [cards[key]["answers"][0]] for key in session_ids}
    for key in session_ids[:2]:
        answers[key] = ["wrong answer", cards[key]["answers"][0]]
    answers[session_ids[2]] = ["wrong answer", "wrong answer"]

    updated, log = run_session(progress, cards, answers, today)
    path = tmp_path / "state.json"
    save_state(path, updated)
    loaded = load_state(path)

    assert loaded == updated
    assert session_summary(log) == {
        "asked": 20,
        "first_try": 17,
        "recovered": 2,
        "missed": 1,
    }

    tomorrow = due_today(list(loaded.values()), today + 1)
    assert set(session_ids[:3]) <= set(tomorrow)
    assert not set(session_ids[3:]) & set(tomorrow)
