def drop_lowest_average(a: int, b: int, c: int) -> float:
    lowest = a

    if b < lowest:
        lowest = b

    if c < lowest:
        lowest = c

    return (a + b + c - lowest) / 2


def letter(score: float) -> str:
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"

    return "F"


def final_report(a: int, b: int, c: int, bonus: int = 0) -> str:
    avg = drop_lowest_average(a, b, c)
    avg += bonus

    if avg > 100:
        avg = 100

    return f"{avg:.1f} {letter(avg)}"


print(final_report(90, 80, 50))
print(final_report(70, 95, 85, bonus=5))



assert drop_lowest_average(90, 80, 50) == 85.0

assert drop_lowest_average(70, 95, 85) == 90.0

assert letter(95) == "A"

assert letter(65) == "D"

assert final_report(70, 95, 85, bonus=5) == "95.0 A"
