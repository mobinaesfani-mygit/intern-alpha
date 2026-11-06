from number_game import (difficulty_settings, evaluate_guess, number_points,)


def test_easy_settings():
    assert difficulty_settings("easy") == (50, 10, 0)


def test_normal_settings():
    assert difficulty_settings("normal") == (100, 7, 10)


def test_hard_settings():
    assert difficulty_settings("hard") == (500, 9, 20)


def test_unknown_level():
    assert difficulty_settings("unknown") is None


def test_guess_is_higher():
    assert evaluate_guess(50, 30) == "higher"


def test_guess_is_lower():
    assert evaluate_guess(50, 70) == "lower"


def test_guess_is_correct():
    assert evaluate_guess(50, 50) == "correct"


def test_winning_points():
    assert number_points(3, 7, 10, True) == 50


def test_losing_points():
    assert number_points(7, 7, 10, False) == 0


def test_win_on_last_attempt_gives_only_bonus():
    assert number_points(
        attempts_used=7,
        max_attempts=7,
        bonus=10,
        won=True,
    ) == 10