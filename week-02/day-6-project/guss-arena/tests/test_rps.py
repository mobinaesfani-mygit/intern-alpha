from rps import decide_winner, match_over, rps_points


def test_draw():
    assert decide_winner("rock", "rock") == "draw"


def test_player_wins_all_three_ways():
    assert decide_winner("rock", "scissors") == "player"
    assert decide_winner("paper", "rock") == "player"
    assert decide_winner("scissors", "paper") == "player"


def test_computer_wins():
    assert decide_winner("rock", "paper") == "computer"


def test_match_not_over():
    assert not match_over(2, 2)


def test_match_over_at_target():
    assert match_over(3, 1)
    assert match_over(0, 3)


def test_points_for_win_and_loss():
    assert rps_points(3, 1) == 45
    assert rps_points(2, 3) == 10