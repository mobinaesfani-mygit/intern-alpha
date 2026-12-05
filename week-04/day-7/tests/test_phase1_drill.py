import pytest

from phase1_drill import (
    is_prime,
    gcd,
    binary_search,
    insertion_sort,
    word_frequencies,
    top_k,
    read_scores_csv,
    InvalidScoreRowError,
)


@pytest.mark.parametrize(
    "n, expected",
    [
        (7, True),
        (9, False),
    ],
)
def test_is_prime(n, expected):
    assert is_prime(n) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (12, 8, 4),
        (54, 24, 6),
    ],
)
def test_gcd(a, b, expected):
    assert gcd(a, b) == expected


@pytest.mark.parametrize(
    "items, target, expected",
    [
        ([1, 3, 5, 7], 5, 2),
        ([1, 3, 5, 7], 8, -1),
    ],
)
def test_binary_search(items, target, expected):
    assert binary_search(items, target) == expected


@pytest.mark.parametrize(
    "items, expected",
    [
        ([5, 2, 4, 1], [1, 2, 4, 5]),
        ([3, 1, 2], [1, 2, 3]),
    ],
)
def test_insertion_sort(items, expected):
    assert insertion_sort(items) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("AI Python AI", {"ai": 2, "python": 1}),
        ("hello hello world", {"hello": 2, "world": 1}),
    ],
)
def test_word_frequencies(text, expected):
    assert word_frequencies(text) == expected


@pytest.mark.parametrize(
    "freq, k, expected",
    [
        (
            {"apple": 3, "banana": 2, "pear": 1},
            2,
            [("apple", 3), ("banana", 2)],
        ),
        (
            {"cat": 2, "ant": 2, "dog": 1},
            2,
            [("ant", 2), ("cat", 2)],
        ),
    ],
)
def test_top_k(freq, k, expected):
    assert top_k(freq, k) == expected


@pytest.mark.parametrize(
    "content, expected",
    [
        (
            "name,score\nAli,18\nSara,20\n",
            [18, 20],
        ),
        (
            "name,score\nMina,15\nReza,17\n",
            [15, 17],
        ),
    ],
)
def test_read_scores_csv(tmp_path, content, expected):
    path = tmp_path / "scores.csv"
    path.write_text(content, encoding="utf-8")

    result = read_scores_csv(path)

    assert [row["score"] for row in result] == expected


def test_read_scores_csv_invalid_row(tmp_path):
    path = tmp_path / "scores.csv"
    path.write_text(
        "name,score\nAli,abc\n",
        encoding="utf-8"
    )

    with pytest.raises(InvalidScoreRowError) as error:
        read_scores_csv(path)

    assert error.value.line_number == 2