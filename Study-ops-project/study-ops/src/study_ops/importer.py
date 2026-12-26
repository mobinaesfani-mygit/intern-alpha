import csv
import io

from study_ops.errors import InvalidCardError
from study_ops.models import make_card
from study_ops.textnorm import normalize


def import_deck(text):
    cards, errors, seen = [], [], {}
    reader = csv.reader(io.StringIO(text, newline=""))

    header = next(reader, None)
    if header is None:
        return cards, errors
    if [column.strip().lower() for column in header[:2]] != ["front", "back"]:
        return cards, [(1, "header must be front,back[,kind]")]

    for row in reader:
        if not row:
            continue

        line = reader.line_num
        if len(row) not in (2, 3):
            errors.append((line, "expected 2 or 3 columns"))
            continue

        try:
            card = make_card(*row)
        except InvalidCardError as e:
            errors.append((line, str(e)))
            continue

        key = normalize(card["front"])
        if key in seen:
            errors.append((line, f"duplicate of line {seen[key]}"))
        else:
            seen[key] = line
            cards.append(card)

    return cards, errors


def export_deck(cards):
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["front", "back", "kind"])

    for card in cards:
        writer.writerow([card["front"], "|".join(card["answers"]), card["kind"]])

    return output.getvalue()
