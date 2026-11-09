from copy import deepcopy

from inventory import (add_item,restock,sell,total_value,low_stock,by_tag,report,)


def sample_inventory():
    return {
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
    }


# add_item tests

def test_add_item_basic():
    inv = sample_inventory()

    result = add_item(
        inv, "SKU-004", "Water", 10, 10000, ["drink", "cold"]
    )

    assert result["SKU-004"]["name"] == "Water"
    assert result["SKU-004"]["qty"] == 10


def test_add_item_duplicate():
    inv = sample_inventory()

    assert add_item(
        inv, "SKU-001", "Tea", 5, 15000, ["drink"]
    ) is None


def test_add_item_does_not_change_original():
    inv = sample_inventory()
    original = deepcopy(inv)

    add_item(inv, "SKU-004", "Water", 10, 10000, ["drink"])

    assert inv == original


# restock tests

def test_restock_basic():
    inv = sample_inventory()

    result = restock(inv, "SKU-001", 5)

    assert result["SKU-001"]["qty"] == 17


def test_restock_missing_sku():
    inv = sample_inventory()

    assert restock(inv, "SKU-999", 5) is None


def test_restock_invalid_amount():
    inv = sample_inventory()

    assert restock(inv, "SKU-001", 0) is None


def test_restock_does_not_change_original():
    inv = sample_inventory()
    original = deepcopy(inv)

    restock(inv, "SKU-001", 5)

    assert inv == original


# sell tests

def test_sell_basic():
    inv = sample_inventory()

    result = sell(inv, "SKU-001", 5)

    assert result["SKU-001"]["qty"] == 7


def test_sell_insufficient_stock():
    inv = sample_inventory()

    assert sell(inv, "SKU-002", 10) is None


def test_sell_invalid_amount():
    inv = sample_inventory()

    assert sell(inv, "SKU-001", -2) is None


def test_sell_does_not_change_original():
    inv = sample_inventory()
    original = deepcopy(inv)

    sell(inv, "SKU-001", 5)

    assert inv == original


# total_value tests

def test_total_value():
    inv = sample_inventory()

    assert total_value(inv) == 600000


def test_total_value_empty():
    assert total_value({}) == 0


# low_stock tests

def test_low_stock():
    inv = sample_inventory()

    assert low_stock(inv) == ["SKU-002"]


# by_tag tests

def test_by_tag():
    inv = sample_inventory()

    assert by_tag(inv) == {
        "drink": ["SKU-001", "SKU-002"],
        "hot": ["SKU-001", "SKU-002"],
        "snack": ["SKU-003"],
        "sweet": ["SKU-003"],
    }


# report tests

def test_report():
    inv = sample_inventory()

    result = report(inv)

    assert "INVENTORY REPORT" in result
    assert "SKU-001" in result
    assert "Tea" in result
    assert "600,000" in result