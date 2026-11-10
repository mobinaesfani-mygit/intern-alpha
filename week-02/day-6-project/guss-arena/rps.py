import random

from io_helpers import ask_choice


CHOICES = ("rock", "paper", "scissors")

BEATS = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper",
}


def decide_winner(player: str, computer: str) -> str:
    """Return player, computer or draw for one round."""
    if player == computer:
        return "draw"

    if BEATS[player] == computer:
        return "player"

    return "computer"


def match_over(player_wins: int, computer_wins: int, target: int = 3) -> bool:
    """Return True when either side reaches the target wins."""
    return player_wins >= target or computer_wins >= target


def rps_points(player_wins: int, computer_wins: int, target: int = 3) -> int:
    """Calculate points for a finished match."""
    bonus = 30 if player_wins >= target else 0
    return bonus + 5 * player_wins


def play_rps(rng: random.Random, target: int = 3) -> tuple [int, bool]:
    """Play a best-of match against the computer and return points."""
    player_wins = 0
    computer_wins = 0
    round_no = 1

    while not match_over(player_wins, computer_wins, target):
        player = ask_choice(
            f"Round {round_no} - rock/paper/scissors: ",
            CHOICES,
        )
        computer = rng.choice(CHOICES)

        result = decide_winner(player, computer)

        if result == "player":
            player_wins += 1
        elif result == "computer":
            computer_wins += 1

        print(
            f"you: {player:<8} cpu: {computer:<8} "
            f"-> {result} [{player_wins}-{computer_wins}]"
        )

        round_no += 1

    points = rps_points(player_wins, computer_wins, target)
    won = player_wins >= target
    print(f"match finished. points: {points}")

    return points, won