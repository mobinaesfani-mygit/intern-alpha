from spend_wise.reports import monthly_report


def test_monthly_report_total():
    expenses = [
        {
            "id": 1,
            "amount": 100000,
            "category": "food",
            "date": "2026-10-01",
            "note": "",
        },
        {
            "id": 2,
            "amount": 200000,
            "category": "rent",
            "date": "2026-10-05",
            "note": "",
        },
        {
            "id": 3,
            "amount": 50000,
            "category": "food",
            "date": "2026-11-01",
            "note": "",
        },
    ]

    report = monthly_report(expenses, {}, 2026, 10)

    assert report["total"] == 300000


def test_monthly_report_total_without_expenses():
    report = monthly_report([], {}, 2026, 10)

    assert report["total"] == 0


def test_monthly_report_days():
    expenses = [
        {
            "id": 1,
            "amount": 100000,
            "category": "food",
            "date": "2026-10-01",
            "note": "",
        },
        {
            "id": 2,
            "amount": 200000,
            "category": "rent",
            "date": "2026-10-05",
            "note": "",
        },
        {
            "id": 3,
            "amount": 50000,
            "category": "food",
            "date": "2026-11-01",
            "note": "",
        },
    ]

    report = monthly_report(expenses, {}, 2026, 10)

    assert report["days"] == 2


def test_monthly_report_days_same_date():
    expenses = [
        {
            "id": 1,
            "amount": 100000,
            "category": "food",
            "date": "2026-10-01",
            "note": "",
        },
        {
            "id": 2,
            "amount": 200000,
            "category": "rent",
            "date": "2026-10-01",
            "note": "",
        },
    ]

    report = monthly_report(expenses, {}, 2026, 10)

    assert report["days"] == 1


def test_monthly_report_statistics():
    expenses = [
        {
            "id": 1,
            "amount": 100000,
            "category": "food",
            "date": "2026-10-01",
            "note": "",
        },
        {
            "id": 2,
            "amount": 200000,
            "category": "food",
            "date": "2026-10-01",
            "note": "",
        },
        {
            "id": 3,
            "amount": 300000,
            "category": "rent",
            "date": "2026-10-05",
            "note": "",
        },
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


def test_monthly_report_budgets():
    expenses = [
        {
            "id": 1,
            "amount": 150000,
            "category": "food",
            "date": "2026-10-01",
            "note": "",
        },
        {
            "id": 2,
            "amount": 200000,
            "category": "fun",
            "date": "2026-10-02",
            "note": "",
        },
    ]

    budget = {
        "food": 100000,
        "fun": 300000,
    }

    report = monthly_report(expenses, budget, 2026, 10)

    assert report["budgets"] == {
        "food": {
            "spent": 150000,
            "limit": 100000,
            "over": True,
            "remaining": -50000,
            "percentage": 150.0,
        },
        "fun": {
            "spent": 200000,
            "limit": 300000,
            "over": False,
            "remaining": 100000,
            "percentage": 66.7,
        },
    }


def test_monthly_report_top_three():
    expenses = [
        {
            "id": 1,
            "amount": 100000,
            "category": "food",
            "date": "2026-10-01",
            "note": "",
        },
        {
            "id": 2,
            "amount": 800000,
            "category": "rent",
            "date": "2026-10-02",
            "note": "",
        },
        {
            "id": 3,
            "amount": 500000,
            "category": "fun",
            "date": "2026-10-03",
            "note": "",
        },
        {
            "id": 4,
            "amount": 300000,
            "category": "food",
            "date": "2026-10-04",
            "note": "",
        },
        {
            "id": 5,
            "amount": 50000,
            "category": "transport",
            "date": "2026-11-01",
            "note": "",
        },
    ]

    report = monthly_report(expenses, {}, 2026, 10)

    assert [expense["id"] for expense in report["top"]] == [2, 3, 4]


def test_monthly_report_year_and_month():
    report = monthly_report([], {}, 2026, 10)

    assert report["year"] == 2026
    assert report["month"] == 10


def test_monthly_report_ignores_other_months():
    expenses = [
        {
            "id": 1,
            "amount": 100000,
            "category": "food",
            "date": "2026-10-01",
            "note": "",
        },
        {
            "id": 2,
            "amount": 200000,
            "category": "rent",
            "date": "2026-11-01",
            "note": "",
        },
    ]

    report = monthly_report(expenses, {}, 2026, 10)

    assert report["total"] == 100000
    assert report["top"] == [expenses[0]]
