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
