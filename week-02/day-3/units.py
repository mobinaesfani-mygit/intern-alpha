def c_to_f(c: float) -> float:
    """Convert Celsius to Fahrenheit."""
    return c * 9 / 5 + 32


def f_to_c(f: float) -> float:
    """Convert Fahrenheit to Celsius."""
    return (f - 32) * 5 / 9


def km_to_mi(km: float) -> float:
    """Convert kilometers to miles."""
    return km * 0.621371


def mi_to_km(mi: float) -> float:
    """Convert miles to kilometers."""
    return mi / 0.621371


def kg_to_lb(kg: float) -> float:
    """Convert kilograms to pounds."""
    return kg * 2.20462


def lb_to_kg(lb: float) -> float:
    """Convert pounds to kilograms."""
    return lb / 2.20462


def convert(value: float, kind: str) -> float | None:
    """
    Convert a value based on the specified conversion type.

    Args:
        value: The number to convert.
        kind: The type of conversion.

    Returns:
        The converted value, or None if the kind is unknown.
    """
    match kind:
        case "c2f":
            return c_to_f(value)

        case "f2c":
            return f_to_c(value)

        case "km2mi":
            return km_to_mi(value)

        case "mi2km":
            return mi_to_km(value)

        case "kg2lb":
            return kg_to_lb(value)

        case "lb2kg":
            return lb_to_kg(value)

        case _:
            return None



assert round(c_to_f(100), 2) == 212.0
assert round(f_to_c(32), 2) == 0.0
assert round(km_to_mi(10), 2) == 6.21
assert round(mi_to_km(5), 2) == 8.05
assert round(kg_to_lb(10), 2) == 22.05
assert round(lb_to_kg(10), 2) == 4.54
assert convert(0, "c2f") == 32.0
assert convert(0, "km2mi") == 0.0
assert convert(0, "kg2lb") == 0.0
assert convert(10, "unknown") is None
assert convert(50, "") is None

print("unit ok")           