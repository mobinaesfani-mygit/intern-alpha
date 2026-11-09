from copy import deepcopy


Inventory = dict[str, dict]

INVENTORY: Inventory = {
    "SKU-001": {
        "name": "Tea",
        "qty": 12,
        "price": 15000,
        "tags": ["drink", "hot"],
    },
    "SKU-002": {
        "name": "Coffee",
        "qty": 4,
        "price": 45000,
        "tags": ["drink", "hot"],
    },
    "SKU-003": {
        "name": "Chocolate",
        "qty": 8,
        "price": 30000,
        "tags": ["snack", "sweet"],
    },
    "SKU-004": {
        "name": "Water",
        "qty": 3,
        "price": 10000,
        "tags": ["drink", "cold"],
    },
}


def add_item(
    inv: Inventory,
    sku: str,
    name: str,
    qty: int,
    price: int,
    tags: list[str],
) -> Inventory | None:
    """Add a new item without changing the original inventory."""

    if sku in inv:
        return None

    new_inv = deepcopy(inv)

    new_inv[sku] = {
        "name": name,
        "qty": qty,
        "price": price,
        "tags": deepcopy(tags),
    }

    return new_inv


def restock(
    inv: Inventory,
    sku: str,
    amount: int,
) -> Inventory | None:
    """Increase item quantity without changing the original inventory."""

    if sku not in inv or amount <= 0:
        return None

    new_inv = deepcopy(inv)
    new_inv[sku]["qty"] += amount

    return new_inv


def sell(
    inv: Inventory,
    sku: str,
    amount: int,
) -> Inventory | None:
    """Sell items if enough stock is available."""

    if sku not in inv or amount <= 0:
        return None

    if inv[sku]["qty"] < amount:
        return None

    new_inv = deepcopy(inv)
    new_inv[sku]["qty"] -= amount

    return new_inv


def total_value(inv: Inventory) -> int:
    """Calculate the total inventory value."""

    return sum(
        item["qty"] * item["price"]
        for item in inv.values()
    )


def low_stock(
    inv: Inventory,
    threshold: int = 5,
) -> list[str]:
    """Return sorted SKUs with quantity below the threshold."""

    return sorted(
        sku
        for sku, item in inv.items()
        if item["qty"] < threshold
    )


def by_tag(inv: Inventory) -> dict[str, list[str]]:
    """Group sorted SKUs by their tags."""

    result = {}

    for sku, item in inv.items():
        for tag in item["tags"]:
            result.setdefault(tag, []).append(sku)

    return {
        tag: sorted(skus)
        for tag, skus in sorted(result.items())
    }


def report(inv: Inventory) -> str:
    """Return a formatted inventory report."""

    lines = [
        "INVENTORY REPORT",
        "-" * 65,
        f"{'SKU':<12} {'NAME':<15} {'QTY':>6} {'PRICE':>12} {'VALUE':>15}",
        "-" * 65,
    ]

    for sku in sorted(inv):
        item = inv[sku]
        value = item["qty"] * item["price"]

        lines.append(
            f"{sku:<12} "
            f"{item['name']:<15} "
            f"{item['qty']:>6} "
            f"{item['price']:>12,} "
            f"{value:>15,}"
        )

    lines.extend([
        "-" * 65,
        f"Total inventory value: {total_value(inv):,}",
    ])

    return "\n".join(lines)


if __name__ == "__main__":
    print(report(INVENTORY))