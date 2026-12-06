import pytest
from inventory import get_low_stock_items


def test_low_stock_default_threshold():
    inv = {"P1": {"main": 5}, "P2": {"main": 50}}
    assert get_low_stock_items(inv) == {"P1": 5}


def test_sums_across_warehouses():
    inv = {"P1": {"main": 4, "east": 4}, "P2": {"main": 6, "east": 6}}
    assert get_low_stock_items(inv) == {"P1": 8}


def test_threshold_boundary_inclusive():
    inv = {"P1": {"main": 10}, "P2": {"main": 11}}
    assert get_low_stock_items(inv) == {"P1": 10}


def test_custom_threshold():
    inv = {"P1": {"main": 20}, "P2": {"main": 30}}
    assert get_low_stock_items(inv, threshold=25) == {"P1": 20}


def test_zero_threshold():
    inv = {"P1": {"main": 0}, "P2": {"main": 1}}
    assert get_low_stock_items(inv, threshold=0) == {"P1": 0}


def test_negative_threshold_returns_empty():
    inv = {"P1": {"main": 0}}
    assert get_low_stock_items(inv, threshold=-1) == {}


def test_empty_inventory():
    assert get_low_stock_items({}) == {}


def test_product_with_no_warehouses_is_zero():
    inv = {"P1": {}}
    assert get_low_stock_items(inv) == {"P1": 0}


def test_all_low():
    inv = {"A": {"main": 1}, "B": {"main": 2}}
    assert get_low_stock_items(inv) == {"A": 1, "B": 2}


def test_does_not_mutate():
    inv = {"P1": {"main": 5}}
    get_low_stock_items(inv)
    assert inv == {"P1": {"main": 5}}


def test_none_inventory_raises():
    with pytest.raises(TypeError):
        get_low_stock_items(None)
