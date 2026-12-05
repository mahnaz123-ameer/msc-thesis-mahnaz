import pytest
from inventory import calculate_total_inventory_value


def make_inventory():
    return {"p1": {"w1": 10}, "p2": {"w1": 5, "w2": 5}}


def test_total_value_multiple_products():
    assert calculate_total_inventory_value(make_inventory(), {"p1": 2, "p2": 3.5}) == 55


def test_total_value_missing_cost_counts_as_zero():
    assert calculate_total_inventory_value(make_inventory(), {"p1": 2}) == 20


def test_total_value_no_costs():
    assert calculate_total_inventory_value(make_inventory(), {}) == 0


def test_total_value_empty_inventory():
    assert calculate_total_inventory_value({}, {"p1": 10}) == 0


def test_total_value_extra_costs_ignored():
    assert calculate_total_inventory_value({"p1": {"w1": 1}}, {"p1": 5, "p9": 100}) == 5


def test_total_value_product_with_no_stock():
    assert calculate_total_inventory_value({"p1": {}}, {"p1": 50}) == 0


def test_total_value_rounded():
    inv = {"p1": {"w1": 1}, "p2": {"w1": 1}}
    assert calculate_total_inventory_value(inv, {"p1": 0.1, "p2": 0.2}) == 0.3


def test_total_value_none_costs_raises():
    with pytest.raises(AttributeError):
        calculate_total_inventory_value(make_inventory(), None)


def test_total_value_none_inventory_raises():
    with pytest.raises(TypeError):
        calculate_total_inventory_value(None, {})


def test_total_value_string_cost_raises():
    with pytest.raises(TypeError):
        calculate_total_inventory_value({"p1": {"w1": 2}}, {"p1": "5"})
