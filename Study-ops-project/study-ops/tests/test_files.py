import pytest

from study_ops.errors import DeckFileError
from study_ops.files import read_deck_file


def test_read_removes_bom_and_crlf(tmp_path):
    deck = tmp_path / "deck.csv"
    deck.write_bytes(b"\xef\xbb\xbffront,back\r\na,1\r\n")

    assert read_deck_file(deck) == "front,back\na,1\n"


def test_missing_deck(tmp_path):
    with pytest.raises(DeckFileError, match="deck not found"):
        read_deck_file(tmp_path / "no.csv")


def test_deck_not_utf8(tmp_path):
    deck = tmp_path / "deck.csv"
    deck.write_bytes("نام".encode("cp1256"))

    with pytest.raises(DeckFileError, match="not UTF-8"):
        read_deck_file(deck)
