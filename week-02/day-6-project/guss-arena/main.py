# main.py

import random

from hangman import play_hangman
from io_helpers import ask_choice
from number_game import play_number_game
from rps import play_rps


BANNER = "═══ GUESS ARENA ═══"


def format_scoreboard(
    total: int,
    wins_number: int,
    wins_rps: int,
    wins_hangman: int
) -> str:
    """Return a multi-line scoreboard string (pure, testable)."""
    return (
        "+----------------------+\n"
        f"| total points   : {total:<4} |\n"
        f"| number wins    : {wins_number:<4} |\n"
        f"| rps wins       : {wins_rps:<4} |\n"
        f"| hangman wins   : {wins_hangman:<4} |\n"
        "+----------------------+"
    )


def main() -> None:
    """Menu loop. Keeps session totals in local variables."""
    rng = random.Random()

    total = 0
    wins_number = 0
    wins_rps = 0
    wins_hangman = 0

    print(BANNER)

    while True:
        choice = ask_choice(
            "[n]umber  [r]ps  [h]angman  [s]cores  [q]uit > ",
            ("n", "r", "h", "s", "q")
        )

        match choice:
            case "n":
                points = play_number_game(rng)
                total += points
                wins_number += 1 if points > 0 else 0

            case "r":
                points = play_rps(rng)
                total += points
                wins_rps += 1 if points > 0 else 0

            case "h":
                points = play_hangman(rng)
                total += points
                wins_hangman += 1 if points > 0 else 0

            case "s":
                print(
                    format_scoreboard(
                        total, wins_number, wins_rps, wins_hangman
                    )
                )

            case "q":
                print(
                    format_scoreboard(
                        total, wins_number, wins_rps, wins_hangman
                    )
                )
                print("thanks for playing!")
                break


if __name__ == "__main__":
    main()