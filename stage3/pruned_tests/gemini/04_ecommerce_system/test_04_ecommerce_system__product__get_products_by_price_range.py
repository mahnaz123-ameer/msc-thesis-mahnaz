import pytest
from product import get_products_by_price_range


def test_normal_mixed_products():
    products = {
        "p1": {"name": "Keyboard", "price": 50.0, "active": True},
        "p2": {"name": "Mouse", "price": 25.0, "active": True},
        "p3": {"name": "Monitor", "price": 300.0, "active": True},
        "p4": {"name": "Headset", "price": 75.0, "active": False},
        "p5": {"name": "Cable", "price": 5.0, "active": True},
    }
    result = get_products_by_price_range(products, 20.0, 100.0)
    assert result == {
        "p1": {"name": "Keyboard", "price": 50.0, "active": True},
        "p2": {"name": "Mouse", "price": 25.0, "active": True},
    }


def test_normal_all_products_match():
    products = {
        "p1": {"price": 10, "active": True},
        "p2": {"price": 20, "active": True},
    }
    result = get_products_by_price_range(products, 5, 25)
    assert result == products


def test_normal_no_products_in_range():
    products = {
        "p1": {"price": 10, "active": True},
        "p2": {"price": 100, "active": True},
    }
    assert get_products_by_price_range(products, 20, 50) == {}


def test_normal_all_matching_prices_inactive():
    products = {
        "p1": {"price": 30, "active": False},
        "p2": {"price": 40, "active": False},
    }
    assert get_products_by_price_range(products, 20, 50) == {}


def test_normal_does_not_mutate_input():
    products = {
        "p1": {"price": 15, "active": True},
        "p2": {"price": 50, "active": True},
    }
    original = {k: v.copy() for k, v in products.items()}
    get_products_by_price_range(products, 10, 20)
    assert products == original


def test_edge_empty_products():
    assert get_products_by_price_range({}, 0, 100) == {}


def test_edge_inclusive_boundaries():
    products = {
        "exact_min": {"price": 10.0, "active": True},
        "exact_max": {"price": 50.0, "active": True},
        "below_min": {"price": 9.99, "active": True},
        "above_max": {"price": 50.01, "active": True},
    }
    result = get_products_by_price_range(products, 10.0, 50.0)
    assert result == {
        "exact_min": {"price": 10.0, "active": True},
        "exact_max": {"price": 50.0, "active": True},
    }


def test_edge_min_equals_max():
    products = {
        "match": {"price": 25, "active": True},
        "inactive_match": {"price": 25, "active": False},
        "other": {"price": 26, "active": True},
    }
    result = get_products_by_price_range(products, 25, 25)
    assert result == {"match": {"price": 25, "active": True}}


def test_edge_min_greater_than_max_returns_empty():
    products = {
        "p1": {"price": 25, "active": True},
    }
    assert get_products_by_price_range(products, 50, 10) == {}


def test_edge_zero_and_negative_prices():
    products = {
        "free": {"price": 0, "active": True},
        "discount": {"price": -5.0, "active": True},
        "paid": {"price": 10, "active": True},
    }
    result = get_products_by_price_range(products, -10.0, 0)
    assert result == {
        "free": {"price": 0, "active": True},
        "discount": {"price": -5.0, "active": True},
    }


def test_edge_infinite_bounds():
    products = {
        "p1": {"price": 1000000, "active": True},
        "p2": {"price": -1000000, "active": True},
    }
    result = get_products_by_price_range(products, float("-inf"), float("inf"))
    assert result == products


def test_edge_truthy_and_falsy_active_values():
    products = {
        "truthy_int": {"price": 10, "active": 1},
        "falsy_int": {"price": 10, "active": 0},
        "falsy_none": {"price": 10, "active": None},
    }
    result = get_products_by_price_range(products, 0, 20)
    assert result == {"truthy_int": {"price": 10, "active": 1}}


def test_invalid_products_none():
    with pytest.raises(AttributeError):
        get_products_by_price_range(None, 0, 100)


def test_invalid_products_non_dict():
    with pytest.raises(AttributeError):
        get_products_by_price_range([{"price": 10, "active": True}], 0, 100)


def test_invalid_product_missing_price_key():
    products = {"p1": {"active": True}}
    with pytest.raises(KeyError):
        get_products_by_price_range(products, 0, 100)


def test_invalid_product_missing_active_key_when_in_range():
    products = {"p1": {"price": 50}}
    with pytest.raises(KeyError):
        get_products_by_price_range(products, 0, 100)


def test_invalid_product_entry_not_subscriptable():
    products = {"p1": None}
    with pytest.raises(TypeError):
        get_products_by_price_range(products, 0, 100)


def test_invalid_bounds_none():
    products = {"p1": {"price": 10, "active": True}}
    with pytest.raises(TypeError):
        get_products_by_price_range(products, None, 100)
    with pytest.raises(TypeError):
        get_products_by_price_range(products, 0, None)


def test_invalid_bounds_non_numeric_string():
    products = {"p1": {"price": 10, "active": True}}
    with pytest.raises(TypeError):
        get_products_by_price_range(products, "0", 100)


def test_invalid_product_price_non_numeric():
    products = {"p1": {"price": "free", "active": True}}
    with pytest.raises(TypeError):
        get_products_by_price_range(products, 0, 100)
