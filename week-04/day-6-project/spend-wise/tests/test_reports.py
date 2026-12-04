from spend_wise.reports import monthly_report


def test_monthly_report_total():
    expenses = [
        {"id": 1, "amount": 100000, "category": "food", "date": "2026-10-01", "note": ""},
        {"id": 2, "amount": 200000, "category": "rent", "date": "2026-10-05", "note": ""},
        {"id": 3, "amount": 50000, "category": "food", "date": "2026-11-01", "note": ""},
    ]

    report = monthly_report(expenses, {}, 2026, 10)

    assert report["total"] == 300000


def test_monthly_report_total_without_expenses():
    report = monthly_report([], {}, 2026, 10)

    assert report["total"] == 0


def test_monthly_report_days():
    expenses = [
        {"id": 1, "amount": 100000, "category": "food", "date": "2026-10-01", "note": ""},
        {"id": 2, "amount": 200000, "category": "rent", "date": "2026-10-05", "note": ""},
        {"id": 3, "amount": 50000, "category": "food", "date": "2026-11-01", "note": ""},
    ]

    report = monthly_report(expenses, {}, 2026, 10)

    assert report["days"] == 2


def test_monthly_report_days_same_date():
    expenses = [
        {"id": 1, "amount": 100000, "category": "food", "date": "2026-10-01", "note": ""},
        {"id": 2, "amount": 200000, "category": "rent", "date": "2026-10-01", "note": ""},
    ]

    report = monthly_report(expenses, {}, 2026, 10)

    assert report["days"] == 1