INTERVALS = {1: 1, 2: 2, 3: 4, 4: 8, 5: 16}  


def new_card(card_id: str, today: int) -> dict:
    """a new card: box 1 and due today."""
    return {"id": card_id, "box": 1, "due": today}
