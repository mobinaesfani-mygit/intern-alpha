from leitner import new_card, review, due_today, stats, plan




def test_review():
    card = new_card("apple", 0)

    assert card == {"id": "apple", "box": 1, "due": 0}
    assert review(card, True, 0) == { "id": "apple", "box": 2, "due": 2}
    assert review({"id": "apple", "box": 3, "due": 0}, False, 0) == {"id": "apple", "box": 1, "due": 1}
    assert review({"id": "apple", "box": 5, "due": 0}, True, 0) == {"id": "apple", "box": 5, "due": 16}
    

def test_due_today():
    cards = [
        {"id": "apple", "box": 2, "due": 5},
        {"id": "brave", "box": 1, "due": 3},
        {"id": "cloud", "box": 3, "due": 6}]

    assert due_today(cards, 5) == ["brave", "apple"]
    assert due_today([], 5) == []
    assert due_today([{"id": "apple", "box": 1, "due": 6}], 5) == []
    assert due_today([{"id": "apple", "box": 2, "due": 5},{"id": "brave", "box": 1, "due": 5},], 5) == ["brave", "apple"]


def test_stats():
   
    assert stats([]) == {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}




def test_plan():
    cards = [
        {"id": "apple", "box": 2, "due": 5},
        {"id": "brave", "box": 1, "due": 3},
        {"id": "cloud", "box": 3, "due": 3},
        {"id": "dream", "box": 1, "due": 5},
        {"id": "eager", "box": 1, "due": 6},]

    
    assert plan(cards, 5, 2) == ["brave", "dream"]
    assert plan(cards, 5, 1) == ["brave"]
    assert plan(cards, 2, 5) == []
    assert plan(cards, 5, 0) == []