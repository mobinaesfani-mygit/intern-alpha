from explorer import (
    STORE,
    all_products,
    in_stock_titles,
    tag_counts,
    category_value,
    find_by_id,
)


# all_products tests

def test_all_products():
    assert len(all_products(STORE)) == 3


def test_all_products_empty_categories():
    assert all_products({"categories": []}) == []


def test_all_products_missing_categories():
    assert all_products({}) == []


def test_all_products_empty_products():
    data = {"categories": [{"name": "Empty", "products": []}]}
    assert all_products(data) == []


# in_stock_titles tests

def test_in_stock_titles():
    assert in_stock_titles(STORE) == [
        "Writing Task 2",
        "Agents from Zero"
    ]


def test_in_stock_titles_no_stock():
    data = {
        "categories": [
            {
                "name": "Test",
                "products": [
                    {"title": "Book", "stock": 0}
                ]
            }
        ]
    }
    assert in_stock_titles(data) == []


def test_in_stock_titles_missing_categories():
    assert in_stock_titles({}) == []


# tag_counts tests

def test_tag_counts():
    result = tag_counts(STORE)

    assert result == {
        "writing": 1,
        "band7": 1,
        "speaking": 1,
        "ai": 1,
        "agents": 1
    }


def test_tag_counts_empty():
    assert tag_counts({"categories": []}) == {}


def test_tag_counts_repeated_tags():
    data = {
        "categories": [
            {
                "products": [
                    {"tags": ["python", "ai"]},
                    {"tags": ["python", "git"]}
                ]
            }
        ]
    }

    assert tag_counts(data) == {
        "python": 2,
        "ai": 1,
        "git": 1
    }


# category_value tests

def test_category_value():
    assert category_value(STORE) == {
        "IELTS": 1800000,
        "Python": 6240000,
        "Empty": 0
    }


def test_category_value_empty_products():
    data = {
        "categories": [
            {"name": "Empty", "products": []}
        ]
    }

    assert category_value(data) == {"Empty": 0}


def test_category_value_zero_stock():
    data = {
        "categories": [
            {
                "name": "Test",
                "products": [
                    {"price": 100, "stock": 0}
                ]
            }
        ]
    }

    assert category_value(data) == {"Test": 0}


def test_category_value_missing_categories():
    assert category_value({}) == {}


# find_by_id tests

def test_find_by_id_existing():
    product = find_by_id(STORE, 3)

    assert product is not None
    assert product["title"] == "Agents from Zero"


def test_find_by_id_missing():
    assert find_by_id(STORE, 999) is None


def test_find_by_id_empty_data():
    assert find_by_id({"categories": []}, 1) is None


def test_find_by_id_missing_categories():
    assert find_by_id({}, 1) is None