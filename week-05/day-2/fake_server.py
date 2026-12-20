import json

BOOKS = [
    {"id": 1, "title": "Atomic Habits", "price": 450000, "discount": 50000},
    {"id": 2, "title": "کار عمیق", "price": 380000, "discount": None},
    {"id": 3, "title": "Python Tricks", "price": 310000},
    {"id": "4", "title": "Clean Code", "price": 520000},  # string id -> skipped
    {"id": 5, "title": "Missing Price"},  # no price -> skipped
    {"id": 6, "title": "کتاب نو", "price": 290000, "discount": 0},
    {"id": 7, "title": "Deep Dive", "price": 600000, "discount": 100000},
]


def server(page, size=2):
    start = (page - 1) * size
    chunk = BOOKS[start : start + size]
    nxt = page + 1 if start + size < len(BOOKS) else None
    return json.dumps({"items": chunk, "page": page, "next": nxt}, ensure_ascii=False)
