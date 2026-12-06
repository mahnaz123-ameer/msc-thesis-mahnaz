import pytest
from product import get_products_by_price_range


@pytest.fixture
def products():
    return {
        "p1": {"price": 100, "active": True},
        "p2": {"price": 500, "active": True},
        "p3": {"price": 1000, "active": True},
        "p4": {"price": 300, "active": False},
    }


def test_range_inclusive(products):
    assert set(get_products_by_price_range(products, 100, 500)) == {"p1", "p2"}


def test_inactive_excluded(products):
    assert "p4" not in get_products_by_price_range(products, 0, 10000)


def test_all_active_in_wide_range(products):
    assert set(get_products_by_price_range(products, 0, 10000)) == {"p1", "p2", "p3"}


def test_min_equals_max(products):
    assert set(get_products_by_price_range(products, 500, 500)) == {"p2"}


def test_no_products_in_range(products):
    assert get_products_by_price_range(products, 101, 499) == {}


def test_min_greater_than_max_returns_empty(products):
    assert get_products_by_price_range(products, 1000, 100) == {}


def test_empty_products():
    assert get_products_by_price_range({}, 0, 100) == {}


def test_float_bounds(products):
    assert set(get_products_by_price_range(products, 99.99, 100.01)) == {"p1"}


def test_non_numeric_bounds_raise(products):
    with pytest.raises(TypeError):
        get_products_by_price_range(products, "0", 100)
