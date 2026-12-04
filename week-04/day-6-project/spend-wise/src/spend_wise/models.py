import re
from datetime import date, timedelta

from spend_wise.errors import (
    InvalidAmountError,
    InvalidDateError,
    UnknownCategoryError,
)

CATEGORIES = {
    "food",
    "transport",
    "rent",
    "fun",
    "bills",
    "health",
    "other",}

FA = str.maketrans("۰۱۲۳۴۵۶۷۸۹","0123456789",)


def parse_amount(amount):
    clean = str(amount).translate(FA)
    clean = re.sub(r"[,٬،_\s]", "", clean)

    if not clean.isascii() or not clean.isdigit():
        raise InvalidAmountError(f"invalid amount: {amount!r}")

    value = int(clean)

    if value <= 0:
        raise InvalidAmountError("amount must be greater than zero")

    return value


def parse_date(text, today=None):
    if not isinstance(text, str):
        raise InvalidDateError(f"invalid date: {text!r}")

    clean = text.translate(FA).strip().lower()

    if today is None:
        today = date.today()

    if clean == "today":
        return today

    if clean == "yesterday":
        return today - timedelta(days=1)

    try:
        if "." in clean:
            day, month, year = clean.split(".")
            clean = f"{year}-{month}-{day}"
        else:
            clean = clean.replace("/", "-")

        parsed = date.fromisoformat(clean)

    except ValueError:
        raise InvalidDateError(f"invalid date: {text!r}") from None

    if parsed.year < 1900:
        raise InvalidDateError(f"invalid year: {text!r}")

    return parsed


def parse_month(value):
    if not isinstance(value, str):
        raise InvalidDateError(f"invalid month: {value!r}")

    if not re.fullmatch(r"\d{4}-\d{2}", value):
        raise InvalidDateError(f"invalid month: {value!r}")

    year, month = map(int, value.split("-"))

    if not 1 <= month <= 12:
        raise InvalidDateError(f"invalid month: {value!r}")

    return year, month


def make_expense(expense_id, amount, category, day=None, note=""):
    clean_category = category.strip().lower()

    if clean_category not in CATEGORIES:
        raise UnknownCategoryError(
            f"unknown category: {category!r}"
        )

    clean_amount = parse_amount(amount)

    if day is None:
        clean_date = date.today()
    elif isinstance(day, date):
        clean_date = day
    else:
        clean_date = parse_date(day)

    return {
        "id": expense_id,
        "amount": clean_amount,
        "category": clean_category,
        "date": clean_date.isoformat(),
        "note": note,
    }