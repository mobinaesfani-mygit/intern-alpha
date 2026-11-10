records = [
    {"name": "Sara", "track": "ALPHA", "scores": [88, 92, 79]},
    {"name": "Ali", "track": "SIGMA", "scores": [95, 60, 70]},
    {"name": "Mina", "track": "ALPHA", "scores": [91, 91, 91]},
    {"name": "Reza", "track": "OMEGA", "scores": []},
    {"name": "Neda", "track": "SIGMA", "scores": [88, 92, 79]},
]


def averages(records: list[dict]) -> dict[str, float]:
    """Calculate the average score for each student."""
    return {
        record["name"]: round(
            sum(record["scores"]) / len(record["scores"])
            if record["scores"] else 0.0,
            1
        )
        for record in records
    }


def ranking(records: list[dict]) -> list[tuple[int, str, float]]:
    """Return students ranked by average score and name."""
    avg = averages(records)

    ordered = sorted(
        records,
        key=lambda record: (-avg[record["name"]], record["name"])
    )

    return [
        (rank, record["name"], avg[record["name"]])
        for rank, record in enumerate(ordered, start=1)
    ]


def track_champions(records: list[dict]) -> dict[str, str]:
    """Return the best student name for each track."""
    avg = averages(records)

    ordered = sorted(
        records,
        key=lambda record: (-avg[record["name"]], record["name"])
    )

    champions = {}

    for record in ordered:
        champions.setdefault(record["track"], record["name"])

    return champions


def format_board(records: list[dict]) -> str:
    """Return an aligned leaderboard table."""
    ranked = ranking(records)

    track_by_name = {
        record["name"]: record["track"]
        for record in records
    }

    rows = [
        ("#", "name", "track", "avg"),
        *[
            (
                str(rank),
                name,
                track_by_name[name],
                f"{avg:.1f}"
            )
            for rank, name, avg in ranked
        ]
    ]

    widths = [
        max(len(value) for value in column)
        for column in zip(*rows)
    ]

    lines = [
        "  ".join(
            value.ljust(width)
            for value, width in zip(row, widths)
        ).rstrip()
        for row in rows
    ]

    return "\n".join(lines)


def consistent_students(
    records: list[dict],
    max_gap: int = 5
) -> list[str]:
    """Return students whose score range is at most max_gap."""
    return [
        record["name"]
        for record in records
        if record["scores"]
        and max(record["scores"]) - min(record["scores"]) <= max_gap
    ]