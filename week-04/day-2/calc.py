class CalcError(Exception):
    pass


class ParseError(CalcError):
    pass


class MathError(CalcError):
    pass


def parse(expr: str) -> tuple[float, str, float]:
    expr = expr.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789"))

    parts = expr.split()
    if len(parts) != 3:
        raise ParseError(f"expected 'NUMBER OP NUMBER', got {len(parts)} parts")

    a, op, b = parts
    if op not in ("+", "-", "*", "/"):
        raise ParseError(f"unknown operator '{op}'")
    try:
        a = float(a)
        b = float(b)
    except ValueError as err:
        raise ParseError("invalid number") from err

    return a, op, b


def compute(a: float, op: str, b: float) -> float:
    if op == "+":
        return a + b

    if op == "-":
        return a - b

    if op == "*":
        return a * b

    if op == "/":
        if b == 0:
            raise MathError("division by zero")
        return a / b

    raise MathError(f"unknown operator '{op}'")


def main():
    print("Simple Calculator (type 'quit' to exit)")

    try:
        while True:
            expr = input("calc> ").strip()

            if expr.lower() == "quit":
                print("bye")
                break

            try:
                a, op, b = parse(expr)
                print(compute(a, op, b))

            except ParseError as err:
                print(f"parse error: {err}")

            except MathError as err:
                print(f"math error: {err}")

    except KeyboardInterrupt:
        print("\nbye")


if __name__ == "__main__":main()