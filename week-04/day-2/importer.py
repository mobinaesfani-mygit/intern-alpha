import csv
import logging
from datetime import date
from pathlib import Path


log = logging.getLogger(__name__)

VALID_CATEGORIES = {"food","transport","housing","health","entertainment","shopping","bills","education",}


class CsvImportError(Exception):
    pass


def import_expenses(path: Path) -> tuple[list[dict], list[str]]:
    expenses = []
    errors = []

    try:
        file = path.open("r", encoding="utf-8-sig", newline="")
    except FileNotFoundError as err:
        raise CsvImportError(f"file not found: {path}") from err

    with file:
        reader = csv.reader(file)
        header = next(reader, None)

        expected_header = ["date", "category", "amount", "note"]

        if header != expected_header:
            raise CsvImportError("invalid CSV header")

        for line_number, row in enumerate(reader, start=2):

            if len(row) != 4:
                message = (f"line {line_number}: expected 4 columns, "f"got {len(row)}")
                errors.append(message)
                log.warning(message)
                continue

            expense_date, category, amount, note = [value.strip() for value in row]

            try:
                expense_date = date.fromisoformat(expense_date)
            except ValueError:
                message = (f"line {line_number}: invalid date "f"'{row[0].strip()}'")
                errors.append(message)
                log.warning(message)
                continue

            if category not in VALID_CATEGORIES:
                message = (f"line {line_number}: unknown category '{category}'")
                errors.append(message)
                log.warning(message)
                continue

            try:
                amount = int(amount)
            except ValueError:
                message = (f"line {line_number}: amount must be a whole "f"number, got '{row[2].strip()}'")
                errors.append(message)
                log.warning(message)
                continue

            if amount < 0:
                message = (f"line {line_number}: amount cannot be negative")
                errors.append(message)
                log.warning(message)
                continue

            expenses.append({"date": expense_date,"category": category,"amount": amount,"note": note,})

    return expenses, errors