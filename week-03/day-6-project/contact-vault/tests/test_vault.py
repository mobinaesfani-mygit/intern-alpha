from copy import deepcopy

from vault import (
    add_contact,
    delete_contact,
    find_by_id,
    next_id,
    toggle_favorite,
    update_contact,
)

BASE = [
    {
        "id": 1, "name": "Mina Rahimi", "phone": "09121234567",
        "email": "mina@example.com", "city": "Tehran",
        "tags": ["student"], "favorite": False,
    }
]


def test_next_id_empty():
    assert next_id([]) == 1


def test_next_id_uses_maximum():
    assert next_id([{"id": 2}, {"id": 7}, {"id": 4}]) == 8


def test_find_by_id_found():
    assert find_by_id(BASE, 1)["name"] == "Mina Rahimi"


def test_find_by_id_missing():
    assert find_by_id(BASE, 99) is None


def test_add_contact_success():
    result, error = add_contact(BASE, {"name": " ali karimi "})
    assert error is None
    assert result[-1]["id"] == 2
    assert result[-1]["name"] == "Ali Karimi"
    assert result[-1]["favorite"] is False


def test_add_contact_phone_normalized():
    result, error = add_contact([], {"name": "Ali", "phone": "+98 912 123 4567"})
    assert error is None
    assert result[0]["phone"] == "09121234567"


def test_add_contact_duplicate_phone():
    result, error = add_contact(BASE, {"name": "Ali", "phone": "09121234567"})
    assert error == "phone already exists"
    assert result == BASE


def test_add_contact_duplicate_email_case_insensitive():
    result, error = add_contact(BASE, {"name": "Ali", "email": "MINA@example.com"})
    assert error == "email already exists"
    assert result == BASE


def test_add_contact_requires_name():
    result, error = add_contact(BASE, {"name": " "})
    assert error == "name is required"
    assert result == BASE


def test_add_contact_invalid_email():
    result, error = add_contact(BASE, {"name": "Ali", "email": "bad-email"})
    assert error == "invalid email"
    assert result == BASE


def test_add_contact_does_not_mutate_input():
    original = deepcopy(BASE)
    add_contact(BASE, {"name": "Ali", "tags": ["Friend"]})
    assert BASE == original


def test_update_name():
    result, error = update_contact(BASE, 1, "name", "  ali karimi ")
    assert error is None
    assert result[0]["name"] == "Ali Karimi"


def test_update_phone_normalizes():
    result, error = update_contact(BASE, 1, "phone", "+98 912 123 4567")
    assert error is None
    assert result[0]["phone"] == "09121234567"


def test_update_duplicate_phone():
    contacts, _ = add_contact(BASE, {"name": "Ali", "phone": "09351234567"})
    result, error = update_contact(contacts, 1, "phone", "09351234567")
    assert error == "phone already exists"
    assert result == contacts


def test_update_duplicate_email():
    contacts, _ = add_contact(BASE, {"name": "Ali", "email": "ali@example.com"})
    result, error = update_contact(contacts, 1, "email", "ali@example.com")
    assert error == "email already exists"
    assert result == contacts


def test_update_unknown_field():
    result, error = update_contact(BASE, 1, "id", 99)
    assert error == "field cannot be edited"
    assert result == BASE


def test_update_missing_contact():
    result, error = update_contact(BASE, 99, "name", "Ali")
    assert error == "contact not found"
    assert result == BASE


def test_update_tags():
    result, error = update_contact(BASE, 1, "tags", "Work, FRIEND, work")
    assert error is None
    assert result[0]["tags"] == ["friend", "work"]


def test_update_does_not_mutate_input():
    original = deepcopy(BASE)
    update_contact(BASE, 1, "name", "Ali")
    assert BASE == original


def test_delete_contact():
    result, error = delete_contact(BASE, 1)
    assert error is None
    assert result == []


def test_delete_missing_contact():
    result, error = delete_contact(BASE, 99)
    assert error == "contact not found"
    assert result == BASE


def test_delete_does_not_mutate_input():
    original = deepcopy(BASE)
    delete_contact(BASE, 1)
    assert BASE == original


def test_id_not_reused_after_delete():
    contacts = [{"id": 1}, {"id": 2}, {"id": 3}]
    remaining, _ = delete_contact(contacts, 3)
    assert next_id(remaining) == 3


def test_toggle_favorite_on():
    result, error = toggle_favorite(BASE, 1)
    assert error is None
    assert result[0]["favorite"] is True


def test_toggle_favorite_off():
    favorite = [{**BASE[0], "favorite": True}]
    result, error = toggle_favorite(favorite, 1)
    assert error is None
    assert result[0]["favorite"] is False


def test_toggle_favorite_missing():
    result, error = toggle_favorite(BASE, 50)
    assert error == "contact not found"
    assert result == BASE
