from datetime import date

import pytest

from spend_wise.models import parse_date


@pytest.mark.parametrize(
    ("text", "today", "expected"),
    [
        ("2026-10-16",
            date(2026, 12, 1),
            date(2026, 10, 16),
        ),
        ("2026/10/16",
            date(2026, 12, 1),
            date(2026, 10, 16),
        ),
        ("16.10.2026",
            date(2026, 12, 1),
            date(2026, 10, 16),
        ),
        ("today",
            date(2026, 12, 1),
            date(2026, 12, 1),
        ),
        ("yesterday",
            date(2026, 12, 1),
            date(2026, 11, 30),
        ),
        ("۲۰۲۶-۱۰-۱۶",
            date(2026, 12, 1),
            date(2026, 10, 16),
        ),
    ],
)
def test_parse_date(text, today, expected):
    assert parse_date(text, today) == expected




@pytest.mark.parametrize(
    "text",
    ["2026-02-30",
    "1899-10-16",
    "2026-13-01",
    "not-a-date",
    "",
    "2026-10",],
)
def test_parse_invalid_date(text):
    from spend_wise.errors import InvalidDateError

    with pytest.raises(InvalidDateError):
        parse_date(text)