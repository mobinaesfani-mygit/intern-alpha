from datetime import date

import pytest

from spend_wise.models import parse_date


@pytest.mark.parametrize(("text", "expected"),
                         
    [("2026-10-16", date(2026, 10, 16)),
     ("2026/10/16", date(2026, 10, 16)),
     ("16.10.2026", date(2026, 10, 16))],)

def test_parse_date(text, expected):
    assert parse_date(text) == expected