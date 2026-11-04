# toolkit.py - terminal-toolkit: a tiny multi-tool CLI (v0.3.0)

APP_NAME = "terminal-toolkit"
VERSION = "0.3.0"
LINE = "=" * 40


def show_menu() -> None:
    print()
    print("[1] Unit converter")
    print("[2] Tip calculator")
    print("[3] Text stats")
    print("[q] Quit")


def ask_float(prompt: str) -> float:
    """Ask for a number; raises ValueError if input is invalid."""
    return float(input(prompt))


def ask_int(prompt: str, low: int, high: int) -> int:
    """Ask for an integer within a specific range."""
    value = int(input(prompt))

    if value < low or value > high:
        raise ValueError(f"value must be between {low} and {high}")

    return value




def convert(value: float, kind: str) -> float | None:
    if kind == "c2f":
        return value * 9 / 5 + 32
    elif kind == "f2c":
        return (value - 32) * 5 / 9
    elif kind == "km2mi":
        return value * 0.621371
    elif kind == "mi2km":
        return value / 0.621371
    elif kind == "kg2lb":
        return value * 2.20462
    elif kind == "lb2kg":
        return value / 2.20462
    else:
        return None


def run_converter() -> None:
    print("-- Unit converter --")
    print("options: c2f, f2c, km2mi, mi2km, kg2lb, lb2kg")

    kind = input("conversion: ").strip().lower()

    try:
        value = ask_float("value: ")
    except ValueError:
        print("Please enter valid numbers.")
        return

    result = convert(value, kind)

    if result is None:
        print(f"Unknown conversion: {kind}")
        return

    if kind == "c2f":
        src, dst = "C", "F"
    elif kind == "f2c":
        src, dst = "F", "C"
    elif kind == "km2mi":
        src, dst = "Km", "Mi"
    elif kind == "mi2km":
        src, dst = "Mi", "Km"
    elif kind == "kg2lb":
        src, dst = "Kg", "Lb"
    else:
        src, dst = "Lb", "Kg"

    print(f"{value:.2f} {src} = {result:.2f} {dst}")



def tip_breakdown(bill: float, percent: float, people: int) -> tuple | None:
    """Return tip, total and per-person amount."""
    if people <= 0:
        return None

    tip = bill * percent / 100
    total = bill + tip

    return tip, total, total / people


def run_tip_calculator() -> None:
    print("-- Tip calculator --")

    try:
        bill = ask_float("Bill amount: ")
        percent = ask_float("Tip percentage: ")
        people = ask_int("Number of people: ", 1, 10**6)
    except ValueError:
        print("Please enter valid numbers (people must be greater than zero).")
        return

    result = tip_breakdown(bill, percent, people)

    if result is None:
        print("Number of people must be greater than zero.")
        return

    tip, total, per_person = result

    print(f"Tip: {tip:,.2f}")
    print(f"Total: {total:,.2f}")
    print(f"Per person: {per_person:,.2f}")




def text_stats(text: str) -> tuple | None:
    """Return text statistics as a tuple, or None if text is empty."""
    words = text.split()

    if not words:
        return None

    characters = len(text)
    characters_no_spaces = len(text.replace(" ", ""))
    word_count = len(words)

    total_length = 0
    longest_word = ""

    for word in words:
        total_length += len(word)

        if len(word) > len(longest_word):
            longest_word = word

    average_length = total_length / word_count
    sentences = text.count(".") + text.count("?") + text.count("!")
    reading_time = word_count / 200 * 60

    return (
        characters,
        characters_no_spaces,
        word_count,
        average_length,
        longest_word,
        sentences,
        reading_time
    )


def run_text_stats() -> None:
    print("-- Text stats --")
    try:
        text = input("Enter a line of text: ")
    except EOFError:
        print("Input ended unexpectedly")
        return

    stats = text_stats(text)

    if stats is None:
        print("No words found.")
        return

    (
        characters,
        characters_no_spaces,
        word_count,
        average_length,
        longest_word,
        sentences,
        reading_time
    ) = stats

    print(f"Characters: {characters}")
    print(f"Characters without spaces: {characters_no_spaces}")
    print(f"Word count: {word_count}")
    print(f"Average word length: {average_length:.1f}")
    print(f"Longest word: {longest_word}")
    print(f"Sentence count: {sentences}")
    print(f"Reading time: {reading_time:.1f} seconds")



def main() -> None:
    print(LINE)
    print(f"{APP_NAME + ' v' + VERSION:^40}")
    print(LINE)

    while True:
        show_menu()
        choice = input("> ").strip().lower()

        if choice == "1":
            run_converter()
        elif choice == "2":
            run_tip_calculator()
        elif choice == "3":
            run_text_stats()
        elif choice == "q":
            print("Goodbye from terminal-toolkit. keep shipping!")
            break
        else:
            print(f"'{choice}' is not a valid option.")


if __name__ == "__main__":
    main()