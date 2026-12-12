import json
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


def read_json(file_path):
    """Read data from a JSON file."""
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def load_faq():
    """Load FAQ data from its JSON file."""
    if not FAQ_FILE.exists():
        raise FileNotFoundError("faq.json was not found.")

    try:
        data = read_json(FAQ_FILE)
    except json.JSONDecodeError as error:
        raise ValueError("faq.json contains invalid JSON.") from error

    if not isinstance(data, list):
        raise ValueError("faq.json must contain a JSON array.")

    return data


def load_tickets():
    """Load tickets from their JSON file."""
    if not TICKETS_FILE.exists():
        return []

    try:
        data = read_json(TICKETS_FILE)
    except json.JSONDecodeError as error:
        raise ValueError("tickets.json contains invalid JSON.") from error

    if not isinstance(data, list):
        raise ValueError("tickets.json must contain a JSON array.")

    return data


def save_tickets(tickets):
    """Save tickets to their JSON file."""
    with open(TICKETS_FILE, "w", encoding="utf-8") as file:
        json.dump(tickets, file, ensure_ascii=False, indent=4)


def search_faq(query):
    """Search FAQ questions and keywords."""
    query = query.strip().lower()
    results = []

    for item in load_faq():
        question = item["question"].lower()
        keywords = [word.lower() for word in item["keywords"]]

        if query in question or any(query in word for word in keywords):
            results.append(item)

    results.sort(key=lambda item: item["id"])
    return results


def main():
    try:
        faq_data = load_faq()
        tickets = load_tickets()
    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        return

    print("Welcome to Support Assistant.")
    show_commands()


if __name__ == "__main__":
    main()