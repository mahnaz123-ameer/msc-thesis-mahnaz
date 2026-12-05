import pytest
from product import get_low_stock_products


@pytest.fixture
def products():
    return {
        "p1": {"stock": 0},
        "p2": {"stock": 10},
        "p3": {"stock": 11},
        "p4": {"stock": 5},
    }


def test_default_threshold_inclusive(products):
    assert set(get_low_stock_products(products)) == {"p1", "p2", "p4"}


def test_custom_threshold(products):
    assert set(get_low_stock_products(products, threshold=5)) == {"p1", "p4"}


def test_zero_threshold(products):
    assert set(get_low_stock_products(products, threshold=0)) == {"p1"}


def test_negative_threshold(products):
    assert get_low_stock_products(products, threshold=-1) == {}


def test_high_threshold_returns_all(products):
    assert get_low_stock_products(products, threshold=1000) == products


def test_returns_same_product_objects(products):
    result = get_low_stock_products(products)
    assert result["p1"] is products["p1"]


def test_empty():
    assert get_low_stock_products({}) == {}


def test_missing_stock_raises():
    with pytest.raises(KeyError):
        get_low_stock_products({"p1": {}})
