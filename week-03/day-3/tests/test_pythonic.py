from pythonic import (
    evens_squared,
    index_of_long_words,
    pair_up,
    has_negative,
    longest_word,
    char_positions,
)


# 1. evens_squared

def test_evens_squared():
    assert evens_squared([1, 2, 3, 4, 6]) == [4, 16, 36]


def test_evens_squared_empty_and_negative():
    assert evens_squared([]) == []
    assert evens_squared([-2, -3, 0]) == [4, 0]


# 2. index_of_long_words

def test_index_of_long_words():
    assert index_of_long_words(
        ["AI", "Python", "Agent", "ML"], 5
    ) == [1, 2]


def test_index_of_long_words_empty():
    assert index_of_long_words([], 3) == []


# 3. pair_up

def test_pair_up():
    assert pair_up(
        ["name", "age", "city"],
        ["Mobina", 22, "Tehran"]
    ) == {
        "name": "Mobina",
        "age": 22,
        "city": "Tehran"
    }


def test_pair_up_empty():
    assert pair_up([], []) == {}


# 4. has_negative

def test_has_negative():
    assert has_negative([1, 2, -3, 4]) is True


def test_has_negative_without_negative_numbers():
    assert has_negative([0, 1, 2, 3]) is False
    assert has_negative([]) is False


# 5. longest_word

def test_longest_word():
    assert longest_word(
        ["AI", "Python", "Agent"]
    ) == "Python"


def test_longest_word_empty_and_equal_lengths():
    assert longest_word([]) == ""
    assert longest_word(["cat", "dog"]) == "cat"


# 6. char_positions

def test_char_positions():
    assert char_positions("hello") == {
        "h": [0],
        "e": [1],
        "l": [2, 3],
        "o": [4]
    }


def test_char_positions_empty():
    assert char_positions("") == {}