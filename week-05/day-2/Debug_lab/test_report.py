import json

from report import sales_report


def make_server(pages):
    return lambda p: json.dumps(pages[p])


def run(pages):
    return json.loads(sales_report(make_server(pages)))


def test_price_is_a_string():
    pages = {1: {"items": [{"title": "a", "price": "100", "discount": 0}], "next": None}}
    assert run(pages)["total"] == 100


def test_discount_is_null():
    pages = {1: {"items": [{"title": "a", "price": 100, "discount": None}], "next": None}}
    assert run(pages)["total"] == 100


def test_second_page_is_read():
    pages = {
        1: {"items": [{"title": "a", "price": 100, "discount": 10}], "next": 2},
        2: {"items": [{"title": "b", "price": 50, "discount": 0}], "next": None},
    }
    result = run(pages)
    assert result["count"] == 2
    assert result["total"] == 140
    assert result["titles"] == ["a", "b"]


def test_persian_stays_readable():
    pages = {1: {"items": [{"title": "کتاب", "price": 100, "discount": 0}], "next": None}}
    out = sales_report(make_server(pages))
    assert "کتاب" in out
    assert "\\u" not in out