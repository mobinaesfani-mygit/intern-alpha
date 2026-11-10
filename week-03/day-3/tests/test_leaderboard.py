from copy import deepcopy

from leaderboard import (
    records,
    averages,
    ranking,
    track_champions,
    format_board,
    consistent_students,
)


def test_averages():
    result = averages(records)

    assert result == {
        "Sara": 86.3,
        "Ali": 75.0,
        "Mina": 91.0,
        "Reza": 0.0,
        "Neda": 86.3,
    }


def test_averages_empty_records():
    assert averages([]) == {}


def test_averages_equal_scores():
    data = [
        {"name": "A", "track": "X", "scores": [80, 90]},
        {"name": "B", "track": "X", "scores": [85, 85]},
    ]

    assert averages(data) == {"A": 85.0, "B": 85.0}


def test_ranking():
    result = ranking(records)

    assert result == [
        (1, "Mina", 91.0),
        (2, "Neda", 86.3),
        (3, "Sara", 86.3),
        (4, "Ali", 75.0),
        (5, "Reza", 0.0),
    ]


def test_ranking_equal_averages():
    data = [
        {"name": "Sara", "track": "X", "scores": [90]},
        {"name": "Ali", "track": "X", "scores": [90]},
    ]

    assert ranking(data) == [
        (1, "Ali", 90.0),
        (2, "Sara", 90.0),
    ]


def test_ranking_empty_records():
    assert ranking([]) == []


def test_track_champions():
    assert track_champions(records) == {
        "ALPHA": "Mina",
        "SIGMA": "Neda",
        "OMEGA": "Reza",
    }


def test_track_champions_tie():
    data = [
        {"name": "Sara", "track": "ALPHA", "scores": [90]},
        {"name": "Ali", "track": "ALPHA", "scores": [90]},
    ]

    assert track_champions(data) == {"ALPHA": "Ali"}


def test_track_champions_empty():
    assert track_champions([]) == {}


def test_format_board():
    expected = (
        "#  name  track  avg\n"
        "1  Mina  ALPHA  91.0\n"
        "2  Neda  SIGMA  86.3\n"
        "3  Sara  ALPHA  86.3\n"
        "4  Ali   SIGMA  75.0\n"
        "5  Reza  OMEGA  0.0"
    )

    assert format_board(records) == expected


def test_format_board_empty():
    assert format_board([]) == "#  name  track  avg"


def test_consistent_students():
    data = [
        {"name": "Sara", "track": "A", "scores": [88, 92, 79]},
        {"name": "Mina", "track": "A", "scores": [91, 91, 91]},
        {"name": "Ali", "track": "B", "scores": [95, 60, 70]},
        {"name": "Reza", "track": "B", "scores": []},
    ]

    assert consistent_students(data) == ["Mina"]


def test_consistent_students_custom_gap():
    data = [
        {"name": "Sara", "track": "A", "scores": [88, 92, 79]},
        {"name": "Mina", "track": "A", "scores": [91, 91, 91]},
    ]

    assert consistent_students(data, max_gap=13) == [
        "Sara",
        "Mina",
    ]


def test_functions_do_not_modify_records():
    original = deepcopy(records)

    averages(records)
    ranking(records)
    track_champions(records)
    format_board(records)
    consistent_students(records)

    assert records == original
    