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


def test_monthly_report_statistics():
    expenses = [
        {"id": 1, "amount": 100000, "category": "food", "date": "2026-10-01", "note": ""},
        {"id": 2, "amount": 200000, "category": "food", "date": "2026-10-01", "note": ""},
        {"id": 3, "amount": 300000, "category": "rent", "date": "2026-10-05", "note": ""},
    ]

    report = monthly_report(expenses, {}, 2026, 10)

    assert report["daily_average"] == 300000
    assert report["by_category"] == {
        "food": 300000,
        "rent": 300000,
    }
    assert report["shares"] == {
        "food": 50.0,
        "rent": 50.0,
    }


def test_monthly_report_statistics_without_expenses():
    report = monthly_report([], {}, 2026, 10)

    assert report["daily_average"] == 0
    assert report["by_category"] == {}
    assert report["shares"] == {}