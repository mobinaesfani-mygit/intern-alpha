from study_ops.errors import DeckFileError


def read_deck_file(path):
    try:
        with open(path, "rb") as source:
            data = source.read()
    except FileNotFoundError:
        raise DeckFileError(f"deck not found: {path}") from None

    try:
        text = data.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise DeckFileError(f"deck is not UTF-8: {path}") from None

    return text.replace("\r\n", "\n")
