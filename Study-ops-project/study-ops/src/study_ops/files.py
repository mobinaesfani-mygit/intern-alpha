import csv
import os

from study_ops.errors import DeckFileError, InvalidCardError
from study_ops.importer import import_deck
from study_ops.models import make_card
from study_ops.textnorm import normalize


def read_deck_file(path):
    try:
        with open(path, "rb") as source:
            data = source.read()
    except FileNotFoundError:
        raise DeckFileError(f"deck not found: {path}") from None

    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise DeckFileError(f"deck is not UTF-8: {path}") from None

    return text.replace("\r\n", "\n")


def append_card(path, front, back, kind="text"):
    card = make_card(front, back, kind)

    text = read_deck_file(path) if os.path.exists(path) else ""
    cards, _ = import_deck(text)
    key = normalize(card["front"])
    if any(normalize(old["front"]) == key for old in cards):
        raise InvalidCardError(f"duplicate: {card['front']}")

    with open(path, "a", encoding="utf-8", newline="") as deck:
        if not text:
            deck.write("front,back,kind\n")
        elif not text.endswith("\n"):
            deck.write("\n")
        writer = csv.writer(deck, lineterminator="\n")
        writer.writerow([card["front"], "|".join(card["answers"]), card["kind"]])

    return card
