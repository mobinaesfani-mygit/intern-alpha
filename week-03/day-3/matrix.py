def zeros(rows: int, cols: int) -> list[list[int]]:
    """Create a rows x cols matrix filled with zeros."""
    return [[0 for _ in range(cols)] for _ in range(rows)]


def identity(n: int) -> list[list[int]]:
    """Create an n x n identity matrix."""
    return [
        [1 if row == col else 0 for col in range(n)]
        for row in range(n)
    ]


def transpose(m: list[list[int]]) -> list[list[int]]:
    """Return the transpose of a matrix."""
    return [list(row) for row in zip(*m)]


def add(
    a: list[list[float]],
    b: list[list[float]]
) -> list[list[float]]:
    """Add two matrices with matching dimensions."""
    if (
        len(a) != len(b)
        or any(len(row_a) != len(row_b) for row_a, row_b in zip(a, b))
    ):
        raise ValueError("Shape mismatch")

    return [
        [x + y for x, y in zip(row_a, row_b)]
        for row_a, row_b in zip(a, b)
    ]


def scale(
    m: list[list[float]],
    k: float
) -> list[list[float]]:
    """Multiply every matrix element by a scalar."""
    return [
        [value * k for value in row]
        for row in m
    ]


def multiply(
    a: list[list[float]],
    b: list[list[float]]
) -> list[list[float]]:
    """
    Multiply two compatible matrices.

    Time complexity: O(m * n * p)
    for an (m x n) matrix multiplied by an (n x p) matrix.
    """
    if a and any(len(row) != len(a[0]) for row in a):
        raise ValueError("Matrix A must be rectangular")

    if b and any(len(row) != len(b[0]) for row in b):
        raise ValueError("Matrix B must be rectangular")

    if a and len(a[0]) != len(b):
        raise ValueError("Shape mismatch")

    columns = zip(*b)

    return [
        [
            sum(x * y for x, y in zip(row, col))
            for col in zip(*b)
        ]
        for row in a
    ]


def pretty(m: list[list[float]]) -> str:
    """Return a matrix as an aligned string."""
    if not m:
        return ""

    columns = list(zip(*m))

    if not columns:
        return "\n".join("" for _ in m)

    widths = [
        max(len(str(value)) for value in column)
        for column in columns
    ]

    return "\n".join(
        " ".join(
            str(value).ljust(width)
            for value, width in zip(row, widths)
        ).rstrip()
        for row in m
    )