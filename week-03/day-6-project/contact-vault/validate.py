
PERSIAN_DIGITS = "۰۱۲۳۴۵۶۷۸۹"
ARABIC_DIGITS = "٠١٢٣٤٥٦٧٨٩"


def to_ascii_digits(text: str) -> str:
    """Convert Persian and Arabic-Indic digits to ASCII digits."""
    table = {}
    for index in range(10):
        table[ord(PERSIAN_DIGITS[index])] = str(index)
        table[ord(ARABIC_DIGITS[index])] = str(index)
    return text.translate(table)


def normalize_phone(raw: str) -> str | None:
    """Return an Iranian mobile number as 09xxxxxxxxx, or None if invalid."""
    digits = "".join(
        char for char in to_ascii_digits(raw) if char.isascii() and char.isdigit()
    )

    if digits.startswith("0098"):
        digits = "0" + digits[4:]
    elif digits.startswith("98") and len(digits) == 12:
        digits = "0" + digits[2:]
    elif digits.startswith("9") and len(digits) == 10:
        digits = "0" + digits

    if len(digits) == 11 and digits.startswith("09"):
        return digits
    return None


def is_valid_email(email: str) -> bool:
    """Apply the project's intentionally simple email validation rules."""
    if not isinstance(email, str) or any(char.isspace() for char in email):
        return False
    if email.count("@") != 1:
        return False

    local, domain = email.split("@")
    if not local or not domain:
        return False
    if "." not in domain:
        return False
    if domain.startswith(".") or domain.endswith("."):
        return False
    return True


def clean_name(name: str) -> str | None:
    """Trim and collapse whitespace, then title-case the name."""
    cleaned = " ".join(name.split())
    if not cleaned:
        return None
    return cleaned.title()


def parse_tags(raw: str | list[str] | None) -> list[str]:
    """Return unique, lowercase, sorted tags."""
    if raw is None:
        return []

    values = raw if isinstance(raw, list) else raw.split(",")
    tags = {item.strip().lower() for item in values if item.strip()}
    return sorted(tags)
