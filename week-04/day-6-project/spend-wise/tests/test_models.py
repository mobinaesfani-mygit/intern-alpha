from datetime import date

import pytest

from spend_wise.errors import (
    InvalidAmountError,
    InvalidDateError,
    UnknownCategoryError,
)
from spend_wise.models import (
    make_expense,
    parse_amount,
    parse_date,
    parse_month,
)


def test_parse_amount():
    assert parse_amount("۱۵۰,۰۰۰") == 150000


def test_parse_amount_invalid():
    with pytest.raises(InvalidAmountError):
        parse_amount("0")


def test_parse_date_iso():
    assert parse_date("2026-12-04") == date(2026, 12, 4)


def test_parse_date_today():
    today = date(2026, 12, 4)
    assert parse_date("today", today) == today


def test_parse_date_yesterday():
    today = date(2026, 12, 4)
    assert parse_date("yesterday", today) == date(2026, 12, 3)


def test_parse_date_invalid():
    with pytest.raises(InvalidDateError):
        parse_date("2026-13-40")


def test_parse_month():
    assert parse_month("2026-12") == (2026, 12)


def test_parse_month_invalid():
    with pytest.raises(InvalidDateError):
        parse_month("2026-13")


def test_make_expense():
    expense = make_expense(1, "250000", " FOOD ", "2026-12-04", "lunch")

    assert expense == {
        "id": 1,
        "amount": 250000,
        "category": "food",
        "date": "2026-12-04",
        "note": "lunch",
    }


def test_make_expense_invalid_category():
    with pytest.raises(UnknownCategoryError):
        make_expense(2, "100000", "shopping")
