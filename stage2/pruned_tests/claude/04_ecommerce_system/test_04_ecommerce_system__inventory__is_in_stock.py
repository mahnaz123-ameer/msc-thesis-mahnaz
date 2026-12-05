import pytest
from inventory import is_in_stock


def make_inventory():
    return {"p1": {"w1": 3, "w2": 2}, "p2": {"w1": 0}}


def test_in_stock_default_quantity():
    assert is_in_stock(make_inventory(), "p1") is True


def test_in_stock_exact_quantity():
    assert is_in_stock(make_inventory(), "p1", 5) is True


def test_not_in_stock_quantity_exceeds():
    assert is_in_stock(make_inventory(), "p1", 6) is False


def test_not_in_stock_zero_stock():
    assert is_in_stock(make_inventory(), "p2") is False


def test_not_in_stock_unknown_product():
    assert is_in_stock(make_inventory(), "p9") is False


def test_zero_quantity_needed_always_true():
    assert is_in_stock(make_inventory(), "p9", 0) is True


def test_stock_spread_across_warehouses_counts():
    assert is_in_stock(make_inventory(), "p1", 4) is True


def test_empty_inventory():
    assert is_in_stock({}, "p1") is False


def test_none_quantity_raises():
    with pytest.raises(TypeError):
        is_in_stock(make_inventory(), "p1", None)


def test_string_quantity_raises():
    with pytest.raises(TypeError):
        is_in_stock(make_inventory(), "p1", "1")


def test_none_inventory_raises():
    with pytest.raises(TypeError):
        is_in_stock(None, "p1")
