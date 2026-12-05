import pytest
from inventory import calculate_stock_value


def make_inventory():
    return {"p1": {"w1": 10, "w2": 5}, "p2": {"w1": 3}}


def test_stock_value_multiple_warehouses():
    assert calculate_stock_value(make_inventory(), "p1", 2.5) == 37.5


def test_stock_value_single_warehouse():
    assert calculate_stock_value(make_inventory(), "p2", 100) == 300


def test_stock_value_unknown_product_is_zero():
    assert calculate_stock_value(make_inventory(), "p999", 50) == 0


def test_stock_value_zero_cost():
    assert calculate_stock_value(make_inventory(), "p1", 0) == 0


def test_stock_value_product_with_no_warehouses():
    assert calculate_stock_value({"p1": {}}, "p1", 10) == 0


def test_stock_value_rounded():
    assert calculate_stock_value({"p1": {"w1": 3}}, "p1", 0.1) == 0.3


def test_stock_value_empty_inventory():
    assert calculate_stock_value({}, "p1", 10) == 0


def test_stock_value_does_not_modify_inventory():
    inv = make_inventory()
    calculate_stock_value(inv, "p1", 2)
    assert inv == make_inventory()


def test_stock_value_none_inventory_raises():
    with pytest.raises(TypeError):
        calculate_stock_value(None, "p1", 10)


def test_stock_value_string_cost_raises():
    with pytest.raises(TypeError):
        calculate_stock_value(make_inventory(), "p1", "2")


def test_stock_value_none_cost_raises():
    with pytest.raises(TypeError):
        calculate_stock_value(make_inventory(), "p1", None)
