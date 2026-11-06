from hangman import (
    MAX_LIVES,apply_guess,gallows,hangman_points,is_solved,mask_word,)

def test_mask_without_guesses():
    assert mask_word("python", "") == "_ _ _ _ _ _"


def test_mask_partial():
    assert mask_word("python", "pn") == "p _ _ _ _ n"


def test_mask_complete():
    assert mask_word("python", "python") == "p y t h o n"


def test_correct_letter_is_a_hit():
    assert apply_guess("python", "", "p") == ("p", True, "hit")


def test_wrong_letter_is_a_miss():
    assert apply_guess("python", "p", "z") == ("pz", False, "miss")


def test_repeated_letter_is_not_added_again():
    assert apply_guess("python", "p", "p") == ("p", False, "repeat")


def test_two_character_input_is_invalid():
    assert apply_guess("python", "", "py") == ("", False, "invalid")


def test_digit_instead_of_letter_is_invalid():
    assert apply_guess("python", "", "7") == ("", False, "invalid")


def test_empty_input_is_invalid():
    assert apply_guess("python", "", "") == ("", False, "invalid")


def test_is_solved_true_and_false():
    assert is_solved("tea", "aet")
    assert not is_solved("tea", "at")


def test_points_for_win_and_loss():
    assert hangman_points("python", lives_left=2, won=True) == 50
    assert hangman_points("python", lives_left=0, won=False) == 0


def test_gallows_line_count():
    for lives in range(MAX_LIVES + 1):
        assert len(gallows(lives).splitlines()) == 5


def test_gallows_zero_lives_has_both_legs():
    drawing = gallows(0)
    assert "/ \\" in drawing


def test_gallows_full_lives_has_no_body():
    drawing = gallows(MAX_LIVES)
    assert "O" not in drawing and "|" not in drawing.splitlines()[2].strip("|")
