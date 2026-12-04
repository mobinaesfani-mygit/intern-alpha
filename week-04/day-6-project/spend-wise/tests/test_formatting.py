from spend_wise.formatting import bar, format_report


def test_bar_proportional_value():
    assert bar(50, 100, 20) == "##########.........."


def test_bar_maximum_zero():
    assert bar(50, 0, 20) == "...................."


def test_format_report_contains_summary():
    report = {
        "year": 2026,
        "month": 10,
        "total": 300000,
        "days": 2,
        "daily_average": 150000,
        "by_category": {"food": 200000, "rent": 100000},
        "shares": {"food": 66.7, "rent": 33.3},
        "budgets": {},
        "top": [],
    }

    result = format_report(report)

    assert "300,000 T" in result
    assert "150,000 T" in result
    assert "food" in result


def test_format_report_contains_budget_and_top_expenses():
    report = {
        "year": 2026,
        "month": 10,
        "total": 150000,
        "days": 1,
        "daily_average": 150000,
        "by_category": {"food": 150000},
        "shares": {"food": 100.0},
        "budgets": {
            "food": {
                "spent": 150000,
                "limit": 100000,
                "over": True,
                "remaining": -50000,
                "percentage": 150.0,
            }
        },
        "top": [
            {
                "id": 1,
                "amount": 150000,
                "category": "food",
                "date": "2026-10-01",
                "note": "lunch",
            }
        ],
    }

    result = format_report(report)

    assert "OVER by 50,000" in result
    assert "lunch" in result
    assert "#1" in result
