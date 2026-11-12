from collections import Counter
import json


STORE = {
    "store": "DiapaZon Books",
    "categories": [
        {
            "name": "IELTS",
            "products": [
                {
                    "id": 1,
                    "title": "Writing Task 2",
                    "price": 450000,
                    "tags": ["writing", "band7"],
                    "stock": 4
                },
                {
                    "id": 2,
                    "title": "Speaking Pro",
                    "price": 380000,
                    "tags": ["speaking"],
                    "stock": 0
                }
            ]
        },
        {
            "name": "Python",
            "products": [
                {
                    "id": 3,
                    "title": "Agents from Zero",
                    "price": 520000,
                    "tags": ["ai", "agents"],
                    "stock": 12
                }
            ]
        },
        {
            "name": "Empty",
            "products": []
        }
    ],
    "meta": {
        "currency": "IRR",
        "updated": "2026-10-16"
    }
}


def all_products(data: dict) -> list[dict]:
    """
    Return all products from all categories.

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    products = []

    for category in data.get("categories") or []:
        if not isinstance(category, dict):
            continue

        for product in category.get("products") or []:
            if isinstance(product, dict):
                products.append(product)

    return products


def in_stock_titles(data: dict) -> list[str]:
    """
    Return titles of products with stock greater than zero.

    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    return [
        product["title"]
        for product in all_products(data)
        if product.get("stock", 0) > 0
        and isinstance(product.get("title"), str)
    ]


def tag_counts(data: dict) -> Counter:
    """
    Count product tags and return them sorted alphabetically.

    Time Complexity: O(n + t log t)
    Space Complexity: O(t)

    n: number of products
    t: number of unique tags
    """
    counts = Counter()

    for product in all_products(data):
        tags = product.get("tags") or []

        if not isinstance(tags, list):
            continue

        counts.update(
            tag for tag in tags
            if isinstance(tag, str)
        )

    return Counter(dict(sorted(counts.items())))


def category_value(data: dict) -> dict[str, int]:
    """
    Calculate total inventory value for each category.

    Inventory value = price * stock.

    Time Complexity: O(n)
    Space Complexity: O(c)

    n: number of products
    c: number of categories
    """
    result = {}

    for category in data.get("categories") or []:
        if not isinstance(category, dict):
            continue

        name = category.get("name")

        if not isinstance(name, str):
            continue

        total = 0

        for product in category.get("products") or []:
            if not isinstance(product, dict):
                continue

            price = product.get("price", 0)
            stock = product.get("stock", 0)

            if (
                isinstance(price, (int, float))
                and not isinstance(price, bool)
                and isinstance(stock, int)
                and not isinstance(stock, bool)
            ):
                total += price * stock

        result[name] = total

    return result


def find_by_id(data: dict, pid: int) -> dict | None:
    """
    Find a product by its ID.

    Return None if the product does not exist.

    Time Complexity: O(n)
    Space Complexity: O(1)
    """
    for product in all_products(data):
        if product.get("id") == pid:
            return product

    return None


if __name__ == "__main__":
    print("All Products:")
    print(json.dumps(all_products(STORE), indent=2, ensure_ascii=False))

    print("\nIn Stock:")
    print(json.dumps(in_stock_titles(STORE), indent=2, ensure_ascii=False))

    print("\nTag Counts:")
    print(json.dumps(tag_counts(STORE), indent=2, ensure_ascii=False))

    print("\nCategory Values:")
    print(json.dumps(category_value(STORE), indent=2, ensure_ascii=False))

    print("\nFind Product ID 3:")
    print(json.dumps(find_by_id(STORE, 3), indent=2, ensure_ascii=False))