from cli import HELP, format_row


def test_format_row_shows_contact_fields():
    contact = {
        "id": 3, "name": "Mina Rahimi", "phone": "09121234567",
        "email": "mina@example.com", "favorite": False,
    }
    assert format_row(contact) == "  #3 | Mina Rahimi | 09121234567 | mina@example.com"


def test_format_row_marks_favorite():
    contact = {
        "id": 1, "name": "Ali", "phone": "", "email": "",
        "favorite": True,
    }
    assert format_row(contact).startswith("* #1 | Ali")


def test_help_contains_all_commands():
    for command in ("add", "list", "show", "search", "edit", "delete",
                    "sort", "fav", "tags", "stats", "help", "quit"):
        assert command in HELP
