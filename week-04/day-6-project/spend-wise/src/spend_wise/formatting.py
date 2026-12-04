def bar(value: int, maximum: int, width: int = 20) -> str:
    """A text bar proportional to value/maximum."""
    if maximum <= 0:
        return "." * width

    filled = round(width * min(value, maximum) / maximum)

    return "#" * filled + "." * (width - filled)


def format_report(report):
    year = report["year"]
    month = report["month"]

    lines = [
        f"spend-wise report - {year:04d}-{month:02d}",
        "=" * 50,
        f"total spent      : {report['total']:,} T",
        (f"daily average    : {report['daily_average']:,} T  ({report['days']} days)"),
        "-" * 50,
        "category      spent        share  chart",
    ]

    for category, spent in sorted(
        report["by_category"].items(),
        key=lambda item: item[1],
        reverse=True,
    ):
        share = report["shares"].get(category, 0)
        chart = bar(spent, report["total"])

        lines.append(f"{category:<13} {spent:>10,} {share:>6.1f}%  {chart}")

    lines.extend(
        [
            "-" * 50,
            "budget        spent / budget          status",
        ]
    )

    for category, info in sorted(report["budgets"].items()):
        spent = info["spent"]
        limit = info["limit"]
        percentage = info["percentage"]

        if info["over"]:
            status = f"OVER by {-info['remaining']:,} ({percentage:.0f}%)"
        else:
            status = f"ok, {info['remaining']:,} left ({percentage:.0f}%)"

        lines.append(f"{category:<13} {spent:>10,} / {limit:>10,}   {status}")

    lines.extend(
        [
            "-" * 50,
            "top 3 expenses",
        ]
    )

    for rank, expense in enumerate(report["top"], start=1):
        lines.append(
            f"#{rank}  {expense['date']}  "
            f"{expense['category']:<10} "
            f"{expense['amount']:>10,}  "
            f"{expense['note']}"
        )

    return "\n".join(lines)
