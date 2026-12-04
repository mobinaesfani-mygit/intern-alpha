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

    budgets = {}

    for category, spent in by_category.items():
        limit = budget.get(category)

        if limit is None:
            continue

        budgets[category] = {
            "spent": spent,
            "limit": limit,
            "over": spent > limit,
            "remaining": limit - spent,
            "percentage": round(spent / limit * 100, 1)
            if limit > 0 else None,
        }

    top = sorted(
        rows,
        key=lambda expense: expense["amount"],
        reverse=True,
    )[:3]

    return {
        "total": total,
        "days": days,
        "daily_average": daily_average,
        "by_category": by_category,
        "shares": shares,
        "budgets": budgets,
        "top": top,
        "year": year,
        "month": month,
    }