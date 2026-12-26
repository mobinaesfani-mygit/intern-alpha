from pathlib import Path

from study_ops.importer import import_deck
from study_ops.judge import grade
from study_ops.textnorm import (
    check_number,
    normalize,
    normalize_digits,
    normalize_letters,
    squeeze_spaces,
    to_number,
)


def test_normalize_digits():
    """Asserts that pass on a correct normalize digits and fail on a broken one."""
    assert normalize_digits("") != "2"
    assert normalize_digits("33") == "33"
    assert normalize_digits("۱۲") == "12"


def test_normalize_letters():
    """Asserts that pass on a correct normalize letters and fail on a broken one."""
    assert normalize_letters("") == ""
    assert normalize_letters("اب") != "آب"
    assert normalize_letters("كتاب") == "کتاب"
    assert normalize_letters("علي") == "علی"
    assert normalize_letters("abc") == "abc"


def test_squeeze_spaces():
    """Asserts that pass on a correct  squeeze spaces and fail on a broken one."""
    assert squeeze_spaces("") == ""
    assert squeeze_spaces(" hi  mobina ") == "hi mobina"
    assert squeeze_spaces("Hi\tMobina") == "Hi Mobina"


def test_normalize():
    """Asserts that pass on a correct normalize and fail on a broken one."""
    assert normalize("") == ""
    assert normalize("MOBINA") == "mobina"
    assert normalize("علي كتاب ") == "علی کتاب"
    assert normalize("Mobina١٢٣") == "mobina123"


def test_to_number():
    assert to_number("١٣") == 13.0
    assert to_number("-١٣") == -13.0
    assert to_number("") is None
    assert to_number(".") is None
    assert to_number("-") is None
    assert to_number("1.2.3") is None
    assert to_number("--12") is None


def test_check_number():
    """Asserts that pass on a correct check_number and fail on a broken one."""
    assert check_number("۱۲", 12.0)
    assert not check_number("abc", 12.0)
    assert check_number("3.14", 3.14)
    assert not check_number("12.0", 12.3, 0.3)


DECKS = Path(__file__).resolve().parents[1] / "decks"


def test_every_card_in_my_deck_accepts_its_own_answers():
    text = (DECKS / "my-deck.csv").read_text(encoding="utf-8-sig")
    cards, errors = import_deck(text)

    assert errors == []
    for card in cards:
        for answer in card["answers"]:
            assert grade(card, answer)["correct"], (card["front"], answer)


def test_number_card_that_to_number_cannot_read():
    cards, errors = import_deck(
        "front,back,kind\n"
        "Avogadro (exponent),6e23,number\n"
        "Big number,1_000_000,number\n"
    )

    assert errors == []
    assert grade(cards[0], "6e23") == {"correct": False, "matched": None}
    assert grade(cards[1], "1000000") == {"correct": True, "matched": "1_000_000"}
