import pytest
from pricing import price_with_tax

def test_price_with_tax():
    assert price_with_tax(100_000) == pytest.approx(109_000)