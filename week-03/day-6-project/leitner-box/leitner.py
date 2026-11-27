INTERVALS = {1: 1, 2: 2, 3: 4, 4: 8, 5: 16}  


def new_card(card_id: str, today: int) -> dict:
    """a new card: box 1 and due today."""
    return {"id": card_id, "box": 1, "due": today}


def review(card: dict, correct: bool, today: int) -> dict:
    """Return a new card after one answer; never change the input card."""
    new = card.copy()

    if correct:
        new["box"] = min(card["box"] + 1, 5)
    else:
        new["box"] = 1

    new["due"] = today + INTERVALS[new["box"]]
    return new

def due_key(card: dict) -> tuple:
    """Sort key for due_today"""
    return (card["due"], card["box"], card["id"])


def due_today(cards: list[dict], today: int) -> list[str]:
    """ids of cards due today or earlier, sorted by due_key ."""
    due = [c for c in cards if c["due"] <= today]
    ordered = sorted(due, key=due_key)
    return [c["id"] for c in ordered]


def stats(cards: list[dict]) -> dict[int, int]:
    """How many cards are in each box, for boxes 1 to 5 (zeros included)."""
    counts = {box: 0 for box in INTERVALS}

    for c in cards:
        counts[c["box"]] += 1

    return counts


def hard_first(card: dict) -> tuple:
    """Sort key for plan."""
    return (card["box"], card["id"])


def plan(cards: list[dict], today: int, limit: int) -> list[str]:
    """At most `limit` due ids for today's session, hardest (lowest box) first."""
    if limit <= 0:
        return []

    due = [c for c in cards if c["due"] <= today]
    ordered = sorted(due, key=hard_first)
    return [c["id"] for c in ordered][:limit]


