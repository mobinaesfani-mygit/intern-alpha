# project 03 - Contact Vault

A small Python command-line contact manager that stores contacts in a local JSON file.


## Features

- Add, list, view, search, edit, and delete contacts
- Normalize Iranian mobile numbers, including Persian and Arabic-Indic digits
- Prevent duplicate phone numbers and email addresses
- Search contacts by name, email, city, and tags with relevance ranking
- Sort by name, city, or ID
- Mark and unmark favorite contacts
- Show tag information and vault statistics
- Save changes immediately to `contacts.json`

## Requirements

- Python 3.12+
- `uv`
- Runtime uses only the Python standard library

## Run

```bash
uv run main.py
```

If `contacts.json` does not exist, Contact Vault starts with an empty list. The application creates the file when the first contact is saved.

## Commands

| Command | Description |
|---|---|
| `add` | Add a contact using interactive prompts |
| `list` | List all contacts |
| `show <id>` | Show one contact |
| `search <words>` | Search name, email, city, and tags |
| `edit <id> <field> <value>` | Edit one field |
| `delete <id>` | Delete after confirmation |
| `sort <name\|city\|id> [desc]` | Sort contacts |
| `fav <id>` | Toggle favorite status |
| `tags` | Show the most-used tags |
| `stats` | Show summary statistics |
| `help` | Show help |
| `quit` | Exit |

## Data model

Each contact is stored as a dictionary:

```json
{
  "id": 3,
  "name": "Mina Rahimi",
  "phone": "09121234567",
  "email": "mina@example.com",
  "city": "Isfahan",
  "tags": ["ielts", "student"],
  "favorite": false
}
```

A list of dictionaries is suitable because each contact has named fields and the whole collection maps naturally to a JSON array. A `set` is useful when checking duplicate values because membership checks are average O(1). The current core also uses direct iteration where it keeps the implementation simple and clear.

## Architecture

```text
main.py
  |
  v
cli.py  --------> vault.py
  |                  |
  |                  v
  |               validate.py
  |
  +-------------> search.py
  |
  v
storage.py  ----> contacts.json
```

- `validate.py`: pure input normalization and validation helpers
- `vault.py`: pure CRUD and favorite operations; it returns new lists
- `search.py`: pure search, sorting, and statistics
- `storage.py`: the only module that reads and writes JSON files
- `cli.py`: terminal input/output and command routing
- `main.py`: application entry point

This is a **pure core, thin shell** design. The core functions do not print, ask for input, or access files. The CLI handles interaction, and the storage module handles persistence.

## Complexity notes

Let `n` be the number of contacts and `m` the number of characters/tags examined.

| Operation | Typical complexity | Reason |
|---|---:|---|
| Add | O(n) | Duplicate checks scan existing contacts |
| Find by ID | O(n) | Linear scan |
| Search | O(n × m) | Each contact's searchable fields are checked |
| Sort | O(n log n) | Python's comparison sort |

## Tests

Run:

```bash
uv run pytest
```

The tests cover validation, phone normalization, pure CRUD behavior, duplicate checks, search ranking, sorting, statistics, and JSON storage using `tmp_path`.

## Lint

```bash
uv run ruff check .
```

## Privacy

`contacts.json` is ignored by Git because it may contain private personal information. Only `sample_contacts.json` contains fictional sample data and can be committed.

## Known limitations

- Email validation follows simple project rules; it does not verify that an email address exists.
- Search uses substring matching, not fuzzy matching.
- The CLI is text-based and does not provide encryption for the local JSON file.

## What I learned

- How to separate pure business logic from terminal interaction and file I/O
- How to validate and normalize user input
- How to write tests for functions that must not mutate their inputs
- How to persist structured data with JSON
- How to use pytest fixtures such as `tmp_path`

## AI usage

AI assistance was used to review edge cases, and improve documentation. I reviewed and tested the code and remain responsible for understanding the final implementation.

## Demo

Due to my system limitations, I was unable to create the demo GIF for this project.