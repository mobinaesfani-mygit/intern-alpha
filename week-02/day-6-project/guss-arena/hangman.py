

import random

MAX_LIVES = 6
WORDS = [
    "python",
    "agent",
    "token",
    "prompt",
    "embedding",
    "vector",
    "tensor",
    "commit",
    "branch",
    "terminal",
]


def mask_word(word: str, guessed: str) -> str:
    """Return the word with unguessed letters replaced by '_', separated by spaces.

    >>> mask_word("python", "pn")
    'p _ _ _ _ n'
    """
    shown = ""
    for ch in word:
        shown += ch if ch in guessed else "_"
        shown += " "
    return shown.strip()


def apply_guess(word: str, guessed: str, letter: str) -> tuple[str, bool, str]:
    """Process one guess.

    Returns (new_guessed, was_correct, message). Does not count lives itself.
    Message is one of 'invalid', 'repeat', 'hit', 'miss'.

    >>> apply_guess("python", "p", "y")
    ('py', True, 'hit')
    >>> apply_guess("python", "p", "p")
    ('p', False, 'repeat')
    """
    if len(letter) != 1 or not letter.isalpha():
        return guessed, False, "invalid"
    if letter in guessed:
        return guessed, False, "repeat"
    new_guessed = guessed + letter
    if letter in word:
        return new_guessed, True, "hit"
    return new_guessed, False, "miss"


def is_solved(word: str, guessed: str) -> bool:
    """True if every letter of word is in guessed."""
    for ch in word:
        if ch not in guessed:
            return False
    return True


def hangman_points(word: str, lives_left: int, won: bool) -> int:
    """Win = 5 * len(word) + 10 * lives_left; loss = 0."""
    if not won:
        return 0
    return 5 * len(word) + 10 * lives_left


def gallows(lives_left: int) -> str:
    """Return a small ASCII drawing for the number of lives left (0..6)."""
    head = "O" if lives_left <= 5 else " "
    body = "|" if lives_left <= 4 else " "
    left_arm = "/" if lives_left <= 3 else " "
    right_arm = "\\" if lives_left <= 2 else " "
    left_leg = "/" if lives_left <= 1 else " "
    right_leg = "\\" if lives_left <= 0 else " "
    return (
        "  +---+\n"
        f"  {head}   |\n"
        f" {left_arm}{body}{right_arm}  |\n"
        f" {left_leg} {right_leg}  |\n"
        " =====+"
    )


def play_hangman(rng: random.Random) -> tuple[int, bool]:
    """Play one game of hangman. Returns points earned."""
    word = rng.choice(WORDS)
    guessed = ""
    lives = MAX_LIVES
    while lives > 0 and not is_solved(word, guessed):
        print(gallows(lives))
        print(f"word: {mask_word(word, guessed)}")
        letter = input("guess a letter: ").strip().lower()
        if letter == "q":
             print("game cancelled!")
             return 0, False
        guessed, _, message = apply_guess(word, guessed, letter)
        if message == "miss":
            lives -= 1
            print(f"  miss. lives: {lives}")
        elif message == "hit":
            print("  hit!")
        elif message == "repeat":
            print("  you already tried that letter")
        else:
            print("  please type a single letter")
    won = is_solved(word, guessed)
    points = hangman_points(word, lives, won)
    if won:
        print(f"word: {mask_word(word, guessed)}")
        print(f"you won! points: {points}")
    else:
        print(gallows(lives))
        print(f"you lost. the word was '{word}'. points: {points}")
    return points, won
