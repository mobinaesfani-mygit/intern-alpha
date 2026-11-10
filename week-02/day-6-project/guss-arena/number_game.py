# number_game.py

import random

from io_helpers import ask_choice, ask_int


def difficulty_settings(level: str) -> tuple[int, int, int] | None:
    """Return (max_number, max_attempts, bonus) for a level, or None if unknown."""
    match level:
        case "easy":
            return 50, 10, 0
        case "normal":
            return 100, 7, 10
        case "hard":
            return 500, 9, 20
        case _:
            return None


def evaluate_guess(secret: int, guess: int) -> str:
    """Return 'higher', 'lower' or 'correct'."""
    if guess < secret:
        return "higher"
    elif guess > secret:
        return "lower"
    return "correct"


def number_points(attempts_used: int, max_attempts: int, bonus: int, won: bool,) -> int:
    """Return 10 points per attempt left after winning, plus the level bonus. 0 if lost."""
    if not won:
        return 0

    attempts_left = max_attempts - attempts_used
    return (attempts_left * 10) + bonus


def play_number_game(rng: random.Random) -> tuple[int, bool]:
    """Play the number guessing game and return the earned points."""
    level = ask_choice(
        "Choose difficulty (easy/normal/hard): ",
        ("easy", "normal", "hard"),
    )

    settings = difficulty_settings(level)

    if settings is None:
        return 0, False

    max_number, max_attempts, bonus = settings
    secret = rng.randint(1, max_number)

    won = False
    attempts_used = 0

    for attempt in range(1, max_attempts + 1):
        guess = ask_int(
            f"Attempt {attempt}/{max_attempts}. Guess a number (1-{max_number}): ",
            1,
            max_number,
        )

        attempts_used += 1
        result = evaluate_guess(secret, guess)

        if result == "correct":
            print("Correct! You won!")
            won = True
            break

        print(result)

    if not won:
        print(f"You lost! The secret number was {secret}.")

    points = number_points(
        attempts_used,
        max_attempts,
        bonus,
        won,
    )

    print(f"Your points: {points}")
    return points, won