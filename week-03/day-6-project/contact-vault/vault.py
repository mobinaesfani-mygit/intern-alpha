
from copy import deepcopy

from validate import clean_name, is_valid_email, normalize_phone, parse_tags

ALLOWED_FIELDS = {"name", "phone", "email", "city", "tags"}


def next_id(contacts: list[dict]) -> int:
    """Return one greater than the largest existing ID."""
    return max((contact["id"] for contact in contacts), default=0) + 1


def find_by_id(contacts: list[dict], contact_id: int) -> dict | None:
    """Find a contact by ID."""
    for contact in contacts:
        if contact["id"] == contact_id:
            return contact
    return None


def add_contact(
    contacts: list[dict], data: dict
) -> tuple[list[dict], str | None]:
    """Return a new contact list and an error message, if validation fails."""
    new_data = deepcopy(data)

    name = clean_name(str(new_data.get("name", "")))
    if name is None:
        return deepcopy(contacts), "name is required"
    new_data["name"] = name

    phone = new_data.get("phone")
    if phone:
        phone = normalize_phone(str(phone))
        if phone is None:
            return deepcopy(contacts), "invalid phone number"
        if any(c.get("phone") == phone for c in contacts):
            return deepcopy(contacts), "phone already exists"
        new_data["phone"] = phone
    else:
        new_data["phone"] = ""

    email = str(new_data.get("email", "")).strip().lower()
    if email:
        if not is_valid_email(email):
            return deepcopy(contacts), "invalid email"
        if any(str(c.get("email", "")).lower() == email for c in contacts):
            return deepcopy(contacts), "email already exists"
    new_data["email"] = email

    city = " ".join(str(new_data.get("city", "")).split()).title()
    new_data["city"] = city
    new_data["tags"] = parse_tags(new_data.get("tags"))
    new_data["favorite"] = bool(new_data.get("favorite", False))

    contact = {
        "id": next_id(contacts),
        "name": name,
        "phone": new_data["phone"],
        "email": email,
        "city": city,
        "tags": new_data["tags"],
        "favorite": new_data["favorite"],
    }
    return contacts + [contact], None


def update_contact(
    contacts: list[dict], contact_id: int, field: str, value
) -> tuple[list[dict], str | None]:
    """Update one allowed field without changing the original list."""
    if field not in ALLOWED_FIELDS:
        return deepcopy(contacts), "field cannot be edited"

    existing = find_by_id(contacts, contact_id)
    if existing is None:
        return deepcopy(contacts), "contact not found"

    updated = deepcopy(contacts)
    target = next(item for item in updated if item["id"] == contact_id)

    if field == "name":
        cleaned = clean_name(str(value))
        if cleaned is None:
            return deepcopy(contacts), "name is required"
        target[field] = cleaned

    elif field == "phone":
        if value:
            phone = normalize_phone(str(value))
            if phone is None:
                return deepcopy(contacts), "invalid phone number"
            if any(
                c["id"] != contact_id and c.get("phone") == phone for c in contacts
            ):
                return deepcopy(contacts), "phone already exists"
            target[field] = phone
        else:
            target[field] = ""

    elif field == "email":
        email = str(value).strip().lower()
        if email and not is_valid_email(email):
            return deepcopy(contacts), "invalid email"
        if email and any(
            c["id"] != contact_id and str(c.get("email", "")).lower() == email
            for c in contacts
        ):
            return deepcopy(contacts), "email already exists"
        target[field] = email

    elif field == "city":
        target[field] = " ".join(str(value).split()).title()

    elif field == "tags":
        target[field] = parse_tags(value)

    return updated, None


def delete_contact(
    contacts: list[dict], contact_id: int
) -> tuple[list[dict], str | None]:
    """Return a new list without the selected contact."""
    if find_by_id(contacts, contact_id) is None:
        return deepcopy(contacts), "contact not found"
    return [deepcopy(c) for c in contacts if c["id"] != contact_id], None


def toggle_favorite(
    contacts: list[dict], contact_id: int
) -> tuple[list[dict], str | None]:
    """Return a new list with the selected contact's favorite flag toggled."""
    if find_by_id(contacts, contact_id) is None:
        return deepcopy(contacts), "contact not found"

    updated = deepcopy(contacts)
    for contact in updated:
        if contact["id"] == contact_id:
            contact["favorite"] = not contact.get("favorite", False)
            break
    return updated, None
