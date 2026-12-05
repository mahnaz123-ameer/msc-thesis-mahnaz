import pytest
from inventory import get_total_stock


def test_total_stock_multiple_warehouses():
    assert get_total_stock({"p1": {"w1": 10, "w2": 5, "w3": 1}}, "p1") == 16


def test_total_stock_single_warehouse():
    assert get_total_stock({"p1": {"w1": 4}}, "p1") == 4


def test_total_stock_unknown_product():
    assert get_total_stock({"p1": {"w1": 4}}, "p2") == 0


def test_total_stock_empty_inventory():
    assert get_total_stock({}, "p1") == 0


def test_total_stock_product_with_no_warehouses():
    assert get_total_stock({"p1": {}}, "p1") == 0


def test_total_stock_zero_in_all_warehouses():
    assert get_total_stock({"p1": {"w1": 0, "w2": 0}}, "p1") == 0


def test_total_stock_other_products_ignored():
    assert get_total_stock({"p1": {"w1": 1}, "p2": {"w1": 99}}, "p1") == 1


def test_total_stock_none_inventory_raises():
    with pytest.raises(TypeError):
        get_total_stock(None, "p1")


def test_total_stock_non_numeric_quantity_raises():
    with pytest.raises(TypeError):
        get_total_stock({"p1": {"w1": "10"}}, "p1")


def test_total_stock_product_entry_not_dict_raises():
    with pytest.raises(AttributeError):
        get_total_stock({"p1": 10}, "p1")
