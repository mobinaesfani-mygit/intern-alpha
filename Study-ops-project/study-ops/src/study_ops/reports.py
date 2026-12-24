def due_forecast(progress, today, days=7):
    if days < 1:
        raise ValueError("days must be at least 1")

    counts = [0] * days
    for card in progress.values():
        gap = card["due"] - today
        if gap < days:
            counts[max(gap, 0)] += 1
    return counts
