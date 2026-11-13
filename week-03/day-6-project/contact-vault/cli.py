
from collections import Counter
from pathlib import Path

from search import get_stats, search_contacts, sort_contacts
from storage import load_contacts, save_contacts
from vault import (
    add_contact,
    delete_contact,
    find_by_id,
    toggle_favorite,
    update_contact,
)

DATA_FILE = Path("contacts.json")

HELP = """Commands:
  add                         Add a contact (interactive prompts)
  list                        List all contacts
  show <id>                   Show one contact
  search <words>              Search name, email, city, and tags
  edit <id> <field> <value>    Edit name, phone, email, city, or tags
  delete <id>                 Delete a contact after confirmation
  sort <name|city|id> [desc]   Sort contacts
  fav <id>                    Toggle favorite status
  tags                        Show all tags and their usage
  stats                       Show vault statistics
  help                        Show this help
  quit                        Save and exit
"""


def format_row(contact: dict) -> str:
    """Format one contact for the list view."""
    mark = "*" if contact.get("favorite") else " "
    phone = contact.get("phone") or "-"
    email = contact.get("email") or "-"
    return (
        f"{mark} #{contact['id']} | {contact['name']} | "
        f"{phone} | {email}"
    )


def _show_contact(contact: dict) -> None:
    print(f"ID: {contact['id']}")
    print(f"Name: {contact.get('name', '')}")
    print(f"Phone: {contact.get('phone') or '-'}")
    print(f"Email: {contact.get('email') or '-'}")
    print(f"City: {contact.get('city') or '-'}")
    print(f"Tags: {', '.join(contact.get('tags', [])) or '-'}")
    print(f"Favorite: {'yes' if contact.get('favorite') else 'no'}")


def _save_after_change(contacts: list[dict], error: str | None):
    if error:
        print(f"Error: {error}")
        return contacts
    save_contacts(DATA_FILE, contacts)
    print("Saved.")
    return contacts


def _add_interactively(contacts: list[dict]) -> list[dict]:
    data = {
        "name": input("Name: "),
        "phone": input("Phone (optional): "),
        "email": input("Email (optional): "),
        "city": input("City (optional): "),
        "tags": input("Tags, comma-separated (optional): "),
    }
    updated, error = add_contact(contacts, data)
    if error:
        print(f"Error: {error}")
        return contacts
    print(f"Added contact #{updated[-1]['id']}.")
    save_contacts(DATA_FILE, updated)
    return updated


def run() -> None:
    """Start the interactive contact vault."""
    try:
        contacts = load_contacts(DATA_FILE)
    except ValueError as error:
        print(error)
        return

    print("Contact Vault is ready. Type 'help' for commands.")
    while True:
        try:
            command = input("vault> ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        if not command:
            continue

        parts = command.split()
        action = parts[0].lower()
        args = parts[1:]

        if action == "quit":
            print("Goodbye!")
            break
        if action == "help":
            print(HELP)
        elif action == "add":
            contacts = _add_interactively(contacts)
        elif action == "list":
            if not contacts:
                print("No contacts yet.")
            else:
                for contact in contacts:
                    print(format_row(contact))
        elif action == "show":
            if len(args) != 1 or not args[0].isdigit():
                print("Usage: show <id>")
                continue
            contact = find_by_id(contacts, int(args[0]))
            if contact is None:
                print("Contact not found.")
            else:
                _show_contact(contact)
        elif action == "search":
            results = search_contacts(contacts, " ".join(args))
            if not results:
                print("No matches.")
            else:
                for contact in results:
                    print(format_row(contact))
        elif action == "edit":
            if len(args) < 3 or not args[0].isdigit():
                print("Usage: edit <id> <field> <value>")
                continue
            updated, error = update_contact(
                contacts, int(args[0]), args[1].lower(), " ".join(args[2:])
            )
            contacts = _save_after_change(updated, error)
        elif action == "delete":
            if len(args) != 1 or not args[0].isdigit():
                print("Usage: delete <id>")
                continue
            contact = find_by_id(contacts, int(args[0]))
            if contact is None:
                print("Contact not found.")
                continue
            confirm = input(f"Delete {contact['name']}? (y/n): ").strip().lower()
            if confirm == "y":
                updated, error = delete_contact(contacts, int(args[0]))
                contacts = _save_after_change(updated, error)
            else:
                print("Cancelled.")
        elif action == "sort":
            if not args or args[0] not in {"name", "city", "id"}:
                print("Usage: sort <name|city|id> [desc]")
                continue
            ordered = sort_contacts(
                contacts,
                by=args[0],
                descending=len(args) > 1 and args[1].lower() == "desc",
            )
            for contact in ordered:
                print(format_row(contact))
        elif action == "fav":
            if len(args) != 1 or not args[0].isdigit():
                print("Usage: fav <id>")
                continue
            updated, error = toggle_favorite(contacts, int(args[0]))
            contacts = _save_after_change(updated, error)
        elif action == "tags":
            tag_counts = Counter(
                tag for contact in contacts for tag in contact.get("tags", [])
            )
            if not tag_counts:
                print("No tags yet.")
            else:
                for tag, count in sorted(tag_counts.items()):
                    print(f"{tag}: {count}")
        elif action == "stats":
            stats = get_stats(contacts)
            print(f"Total contacts: {stats['total']}")
            print(f"Cities: {stats['by_city']}")
            print(f"Top tags: {stats['top_tags']}")
            print(f"Missing email: {stats['missing_email']}")
            print(f"Favorites: {stats['favorites']}")
        else:
            print("Unknown command. Type 'help'.")


if __name__ == "__main__":
    run()
