from study_ops.leitner import new_card
from study_ops.textnorm import normalize


def card_id(card):
    return normalize(card["front"])


def sync_deck(progress, cards, today, limit=None):
    result = dict(progress)
    added = []

    for card in cards:
        key = card_id(card)
        if key in result:
            continue

        old = next((k for k in result if normalize(k) == key), None)
        if old is not None:
            moved = dict(result.pop(old))
            moved["id"] = key
            result[key] = moved
            continue

        if limit is not None and len(added) >= limit:
            continue

        result[key] = new_card(key, today)
        added.append(key)

    return result, added
