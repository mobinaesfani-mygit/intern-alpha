
from collections import Counter

SEARCH_WEIGHTS = {"name": 3, "tags": 2, "email": 1, "city": 1}


def search_contacts(contacts: list[dict], query: str) -> list[dict]:
    """Find matching contacts and rank them by field relevance."""
    needle = query.strip().lower()
    if not needle:
        return []

    matches = []
    for contact in contacts:
        score = 0
        for field, weight in SEARCH_WEIGHTS.items():
            value = contact.get(field, "")
            if isinstance(value, list):
                matched = any(needle in str(item).lower() for item in value)
            else:
                matched = needle in str(value).lower()
            if matched:
                score += weight
        if score:
            matches.append((score, contact))

    matches.sort(key=lambda item: (-item[0], item[1].get("name", "").lower()))
    return [contact for _, contact in matches]


def sort_contacts(
    contacts: list[dict],
    by: str = "name",
    descending: bool = False,
    favorites_first: bool = False,
) -> list[dict]:
    """Return a sorted copy of contacts."""
    if by not in {"name", "city", "id"}:
        raise ValueError("sort field must be name, city, or id")

    def key(contact):
        value = contact.get(by, "")
        if isinstance(value, str):
            value = value.lower()
        if favorites_first:
            return (not contact.get("favorite", False), value)
        return value

    return sorted(contacts, key=key, reverse=descending)


def get_stats(contacts: list[dict]) -> dict:
    """Return summary statistics for the contact list."""
    cities = Counter(
        contact.get("city", "") for contact in contacts if contact.get("city")
    )
    tags = Counter(
        tag for contact in contacts for tag in contact.get("tags", [])
    )
    return {
        "total": len(contacts),
        "by_city": dict(cities),
        "top_tags": tags.most_common(3),
        "missing_email": sum(not contact.get("email") for contact in contacts),
        "favorites": sum(bool(contact.get("favorite")) for contact in contacts),
    }
