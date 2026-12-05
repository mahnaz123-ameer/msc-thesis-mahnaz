import pytest
from inventory import get_out_of_stock_items


def test_returns_zero_stock_products():
    inv = {"P1": {"main": 0}, "P2": {"main": 5}}
    assert get_out_of_stock_items(inv) == ["P1"]


def test_zero_across_all_warehouses():
    inv = {"P1": {"main": 0, "east": 0}, "P2": {"main": 0, "east": 3}}
    assert get_out_of_stock_items(inv) == ["P1"]


def test_empty_warehouse_dict_counts_as_zero():
    inv = {"P1": {}}
    assert get_out_of_stock_items(inv) == ["P1"]


def test_none_out_of_stock():
    inv = {"P1": {"main": 1}, "P2": {"main": 2}}
    assert get_out_of_stock_items(inv) == []


def test_empty_inventory():
    assert get_out_of_stock_items({}) == []


def test_preserves_order():
    inv = {"C": {"main": 0}, "A": {"main": 0}, "B": {"main": 1}}
    assert get_out_of_stock_items(inv) == ["C", "A"]


def test_returns_list():
    assert isinstance(get_out_of_stock_items({"P1": {"main": 0}}), list)


def test_does_not_mutate():
    inv = {"P1": {"main": 0}}
    get_out_of_stock_items(inv)
    assert inv == {"P1": {"main": 0}}


def test_none_inventory_raises():
    with pytest.raises(TypeError):
        get_out_of_stock_items(None)
