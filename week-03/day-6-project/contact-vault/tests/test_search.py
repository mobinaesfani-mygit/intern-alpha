import pytest

from search import get_stats, search_contacts, sort_contacts

CONTACTS = [
    {
        "id": 1, "name": "Mina Rahimi", "phone": "", "email": "mina@example.com",
        "city": "Tehran", "tags": ["student", "ielts"], "favorite": False,
    },
    {
        "id": 2, "name": "Ali Mina", "phone": "", "email": "",
        "city": "Isfahan", "tags": ["friend"], "favorite": True,
    },
    {
        "id": 3, "name": "Sara Ahmadi", "phone": "", "email": "sara@example.com",
        "city": "Mina City", "tags": ["work"], "favorite": False,
    },
]


def test_search_empty_query():
    assert search_contacts(CONTACTS, "  ") == []


def test_search_no_results():
    assert search_contacts(CONTACTS, "nobody") == []


def test_search_case_insensitive():
    assert search_contacts(CONTACTS, "MINA")[0]["id"] == 1


def test_search_name_scores_higher_than_city():
    results = search_contacts(CONTACTS, "mina")
    assert results[0]["id"] == 1
    assert results[0]["name"] == "Mina Rahimi"


def test_search_matches_tags():
    assert search_contacts(CONTACTS, "ielts")[0]["id"] == 1


def test_search_matches_email():
    assert search_contacts(CONTACTS, "example.com")[0]["id"] == 1


def test_sort_by_name():
    result = sort_contacts(CONTACTS, by="name")
    assert [c["name"] for c in result] == ["Ali Mina", "Mina Rahimi", "Sara Ahmadi"]


def test_sort_descending():
    result = sort_contacts(CONTACTS, by="id", descending=True)
    assert [c["id"] for c in result] == [3, 2, 1]


def test_sort_favorites_first():
    result = sort_contacts(CONTACTS, favorites_first=True)
    assert result[0]["favorite"] is True


def test_sort_invalid_field():
    with pytest.raises(ValueError):
        sort_contacts(CONTACTS, by="phone")


def test_stats_empty():
    assert get_stats([]) == {
        "total": 0, "by_city": {}, "top_tags": [],
        "missing_email": 0, "favorites": 0,
    }


def test_stats_counts_values():
    stats = get_stats(CONTACTS)
    assert stats["total"] == 3
    assert stats["missing_email"] == 1
    assert stats["favorites"] == 1
    assert stats["by_city"]["Tehran"] == 1


def test_stats_top_three_tags():
    stats = get_stats(CONTACTS)
    assert len(stats["top_tags"]) <= 3
    assert ("student", 1) in stats["top_tags"]
