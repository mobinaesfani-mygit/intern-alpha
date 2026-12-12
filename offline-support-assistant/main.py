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


def create_ticket(title, description):
    """Create and save a new support ticket."""
    title = title.strip()
    description = description.strip()

    if not title or not description:
        return None

    tickets = load_tickets()

    if tickets:
        new_id = max(ticket["id"] for ticket in tickets) + 1
    else:
        new_id = 1

    ticket = {
        "id": new_id,
        "title": title,
        "description": description,
        "status": "Open",
    }

    tickets.append(ticket)
    save_tickets(tickets)

    return ticket


def get_ticket(ticket_id):
    """Find a ticket by its ID."""
    tickets = load_tickets()

    for ticket in tickets:
        if ticket["id"] == ticket_id:
            return ticket

    return None


def handle_command(command):
    """Identify and process the user's command."""
    command = command.strip()

    if not command:
        show_commands()
        return

    parts = command.split(maxsplit=1)
    action = parts[0].lower()

    if action == "help":
        if len(parts) < 2 or not parts[1].strip():
            print("Usage: help <search text>")
            return

        results = search_faq(parts[1])

        if not results:
            print("No related answer found. Use 'report' to submit an issue.")
            return

        for item in results:
            print(f"\nQ: {item['question']}")
            print(f"A: {item['answer']}")

    elif action == "commands":
        show_commands()

    elif action == "report":
        print("Please enter the ticket details.")

        while True:
            title = input("Title: ").strip()

            if title:
                break

            print("Title cannot be empty.")

        while True:
            description = input("Description: ").strip()

            if description:
                break

            print("Description cannot be empty.")

        ticket = create_ticket(title, description)

        if ticket:
            print(
                f"Ticket created successfully. ID: {ticket['id']}"
            )

    elif action == "status":
        if len(parts) < 2:
            print("Please provide a ticket ID.")
            return

        try:
            ticket_id = int(parts[1])
        except ValueError:
            print("Ticket ID must be a number.")
            return

        ticket = get_ticket(ticket_id)

        if ticket is None:
            print("Ticket not found.")
            return

        print(f"Title: {ticket['title']}")
        print(f"Description: {ticket['description']}")
        print(f"Status: {ticket['status']}")

    elif action == "exit":
        print("Goodbye!")

    else:
        print("Unknown command.")
        show_commands()


def main():
    try:
        load_faq()
        load_tickets()
    except (OSError, ValueError) as error:
        print(f"Error: {error}")
        return

    print("Welcome to Support Assistant!")
    show_commands()

    while True:
        try:
            command = input("\nEnter a command: ").strip()

            if command.lower() == "exit":
                print("Goodbye!")
                break

            handle_command(command)

        except (OSError, ValueError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()