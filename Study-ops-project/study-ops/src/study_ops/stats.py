def session_summary(log):
    first, last = {}, {}
    for card_id, ok in log:
        if not isinstance(ok, bool):
            raise ValueError(f"bad result for {card_id}")  # noqa: TRY004
        if card_id not in first:
            first[card_id] = ok
        last[card_id] = ok

    asked = len(first)
    first_try = sum(1 for key in first if first[key])
    recovered = sum(1 for key in first if not first[key] and last[key])

    return {
        "asked": asked,
        "first_try": first_try,
        "recovered": recovered,
        "missed": asked - first_try - recovered,
    }


def summary_by_kind(log, cards):
    totals = {}
    seen = set()

    for card_id, correct in log:
        if card_id in seen:
            continue
        seen.add(card_id)

        kind = cards[card_id]["kind"]
        counts = totals.setdefault(kind, {"asked": 0, "first_try": 0})
        counts["asked"] += 1
        if correct:
            counts["first_try"] += 1

    return totals


def hardest_cards(progress, n):
    if n <= 0:
        return []
    unlearned = [card for card in progress.values() if card["box"] < 5]
    ranked = sorted(unlearned, key=lambda c: (c["box"], c["due"], c["id"]))
    return [card["id"] for card in ranked[:n]]
