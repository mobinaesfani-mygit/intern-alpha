import pytest

from text_analyzer import (word_frequencies,top_words,unique_words,common_words,group_by_length,first_repeated_word,)


# word_frequencies tests

def test_word_frequencies_basic():
    text = "The agent called the tool. The tool answered!"
    assert word_frequencies(text) == {
        "the": 3,
        "agent": 1,
        "called": 1,
        "tool": 2,
        "answered": 1,
    }


def test_word_frequencies_empty():
    assert word_frequencies("") == {}


def test_word_frequencies_punctuation():
    assert word_frequencies("Hello, hello! World.") == {
        "hello": 2,
        "world": 1,
    }


def test_word_frequencies_persian():
    assert word_frequencies("سلام دنیا سلام!") == {
        "سلام": 2,
        "دنیا": 1,
    }


# top_words tests

def test_top_words_basic():
    freq = {"apple": 2, "banana": 3, "orange": 1}
    assert top_words(freq, 2) == [
        ("banana", 3),
        ("apple", 2),
    ]


def test_top_words_alphabetical_tie():
    freq = {"zebra": 2, "apple": 2, "banana": 2}
    assert top_words(freq, 3) == [
        ("apple", 2),
        ("banana", 2),
        ("zebra", 2),
    ]


def test_top_words_empty():
    assert top_words({}, 3) == []


# unique_words tests

def test_unique_words_basic():
    assert unique_words("cat dog cat") == {"cat", "dog"}


def test_unique_words_empty():
    assert unique_words("") == set()


def test_unique_words_persian():
    assert unique_words("سلام دنیا سلام") == {"سلام", "دنیا"}


# common_words tests

def test_common_words_basic():
    assert common_words(
        "python agent ai",
        "agent developer python"
    ) == {"python", "agent"}


def test_common_words_no_match():
    assert common_words("apple orange", "banana grape") == set()


# group_by_length tests

def test_group_by_length_basic():
    assert group_by_length("cat dog apple bat") == {
        3: ["bat", "cat", "dog"],
        5: ["apple"],
    }


def test_group_by_length_empty():
    assert group_by_length("") == {}


# first_repeated_word tests

def test_first_repeated_word_basic():
    assert first_repeated_word(
        "The agent called the tool. The tool answered!"
    ) == "the"


def test_first_repeated_word_no_repeat():
    assert first_repeated_word("python agent developer") is None


def test_first_repeated_word_empty():
    assert first_repeated_word("") is None