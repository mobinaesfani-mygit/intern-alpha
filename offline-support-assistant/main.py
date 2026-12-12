from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent

FAQ_FILE = BASE_DIR / "faq.json"
TICKETS_FILE = BASE_DIR / "tickets.json"


def show_commands():
    """Display available commands."""
    print("""
Available commands:

help <search text>
report
status <ticket id>
commands
exit
""")


def main():
    print("Welcome to Support Assistant.")
    show_commands()


if __name__ == "__main__":
    main()