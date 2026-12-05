import pytest
from inventory import get_stock_in_warehouse

def test_get_stock_normal_case():
    inventory = {
        "p1": {"wh1": 10, "wh2": 5},
        "p2": {"wh1": 20}
    }
    assert get_stock_in_warehouse(inventory, "p1", "wh1") == 10
    assert get_stock_in_warehouse(inventory, "p1", "wh2") == 5

def test_get_stock_product_not_in_inventory():
    inventory = {
        "p1": {"wh1": 10}
    }
    assert get_stock_in_warehouse(inventory, "p_nonexistent", "wh1") == 0

def test_get_stock_warehouse_not_in_product_inventory():
    inventory = {
        "p1": {"wh1": 10}
    }
    assert get_stock_in_warehouse(inventory, "p1", "wh_nonexistent") == 0

def test_get_stock_empty_inventory():
    inventory = {}
    assert get_stock_in_warehouse(inventory, "p1", "wh1") == 0

def test_get_stock_empty_warehouse_dict():
    inventory = {
        "p1": {}
    }
    assert get_stock_in_warehouse(inventory, "p1", "wh1") == 0

def test_get_stock_zero_quantity():
    inventory = {
        "p1": {"wh1": 0}
    }
    assert get_stock_in_warehouse(inventory, "p1", "wh1") == 0

def test_get_stock_none_keys():
    inventory = {
        None: {None: 15}
    }
    assert get_stock_in_warehouse(inventory, None, None) == 15
