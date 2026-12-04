def monthly_report(expenses, budget, year, month):
    prefix = f"{year:04d}-{month:02d}-"

    rows = [
        expense
        for expense in expenses
        if expense["date"].startswith(prefix)
    ]

    total = sum(expense["amount"] for expense in rows)
    days = len({expense["date"] for expense in rows})

    return {
        "total": total,
        "days": days,
    }