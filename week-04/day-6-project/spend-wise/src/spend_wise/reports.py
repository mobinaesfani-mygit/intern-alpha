def monthly_report(expenses, budget, year, month):
    prefix = f"{year:04d}-{month:02d}-"

    rows = [
        expense
        for expense in expenses
        if expense["date"].startswith(prefix)
    ]

    total = sum(expense["amount"] for expense in rows)

    days = len({expense["date"] for expense in rows})

    daily_average = round(total / days) if days else 0

    by_category = {}

    for expense in rows:
        category = expense["category"]
        by_category[category] = (
            by_category.get(category, 0) + expense["amount"]
        )

    shares = {
        category: round(amount / total * 100, 1)
        for category, amount in by_category.items()
    } if total else {}

    return {
        "total": total,
        "days": days,
        "daily_average": daily_average,
        "by_category": by_category,
        "shares": shares,
    }