import pytest

from study_ops.reports import due_forecast


def test_overdue_last_day_and_outside():
    progress = {
        "old": {"due": 8},
        "now": {"due": 10},
        "last": {"due": 16},
        "far": {"due": 17},
    }

    assert due_forecast(progress, 10) == [2, 0, 0, 0, 0, 0, 1]


def test_days_must_be_at_least_one():
    with pytest.raises(ValueError, match="days must be at least 1"):
        due_forecast({}, 10, days=0)
