from datetime import date, timedelta

from spend_wise.errors import InvalidDateError


FA = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")


def parse_date(text: str, today: date | None = None) -> date:
    clean = text.translate(FA).strip().lower()

    if today is None:
        today = date.today()

    if clean == "today":
        return today

    if clean == "yesterday":
        return today - timedelta(days=1)

    try:
        if "." in clean:
            day, month, year = clean.split(".")
            clean = f"{year}-{month}-{day}"
        else:
            clean = clean.replace("/", "-")

        value = date.fromisoformat(clean)

    except (ValueError, TypeError):
        raise InvalidDateError(f"invalid date: {text!r}") from None

    if value.year < 1900:
        raise InvalidDateError(f"year looks wrong (solar date?): {text!r}")

    return value