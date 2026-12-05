import pytest
from cart import validate_stock_availability


def _products():
    return {
        "p1": {"stock": 10},
        "p2": {"stock": 0},
        "p3": {"stock": 5},
    }


def test_all_in_stock():
    carts = {"u1": {"p1": {"quantity": 3, "price": 1}, "p3": {"quantity": 5, "price": 1}}}
    assert validate_stock_availability(carts, "u1", _products()) == []


def test_out_of_stock_item():
    carts = {"u1": {"p2": {"quantity": 1, "price": 1}}}
    assert validate_stock_availability(carts, "u1", _products()) == ["p2"]


def test_quantity_exceeds_stock():
    carts = {"u1": {"p3": {"quantity": 6, "price": 1}}}
    assert validate_stock_availability(carts, "u1", _products()) == ["p3"]


def test_quantity_equals_stock_ok():
    carts = {"u1": {"p3": {"quantity": 5, "price": 1}}}
    assert validate_stock_availability(carts, "u1", _products()) == []


def test_unknown_product_flagged():
    carts = {"u1": {"pX": {"quantity": 1, "price": 1}}}
    assert validate_stock_availability(carts, "u1", _products()) == ["pX"]


def test_mixed_preserves_order():
    carts = {"u1": {
        "p2": {"quantity": 1, "price": 1},
        "p1": {"quantity": 1, "price": 1},
        "pX": {"quantity": 1, "price": 1},
        "p3": {"quantity": 9, "price": 1},
    }}
    assert validate_stock_availability(carts, "u1", _products()) == ["p2", "pX", "p3"]


def test_empty_cart():
    assert validate_stock_availability({"u1": {}}, "u1", _products()) == []


def test_user_without_cart():
    assert validate_stock_availability({}, "u1", _products()) == []


def test_empty_products_flags_all():
    carts = {"u1": {"p1": {"quantity": 1, "price": 1}, "p2": {"quantity": 1, "price": 1}}}
    assert sorted(validate_stock_availability(carts, "u1", {})) == ["p1", "p2"]


def test_does_not_mutate():
    carts = {"u1": {"p1": {"quantity": 3, "price": 1}}}
    products = _products()
    validate_stock_availability(carts, "u1", products)
    assert carts == {"u1": {"p1": {"quantity": 3, "price": 1}}}
    assert products == _products()


def test_returns_list():
    assert isinstance(validate_stock_availability({}, "u1", {}), list)


def test_missing_stock_key_raises():
    carts = {"u1": {"p1": {"quantity": 1, "price": 1}}}
    with pytest.raises(KeyError):
        validate_stock_availability(carts, "u1", {"p1": {}})
