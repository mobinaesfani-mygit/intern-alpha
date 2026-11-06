# io_helpers.py

def ask_int(prompt: str, low: int, high: int) -> int:
    """Ask until the user enters an integer in [low, high]."""
    while True:
        raw = input(prompt).strip()
        if raw.lstrip("-").isdigit():
            value = int(raw)
            if low <= value <= high:
                return value

        print(f"  please enter a whole number between {low} and {high}")


def ask_choice(prompt: str, options: tuple[str, ...]) -> str:
    """Ask until the user types one of the options (case-insensitive)."""
    while True:
        raw = input(prompt).strip().lower()
        if raw in options:
            return raw

        print(f"  choose one of: {', '.join(options)}")