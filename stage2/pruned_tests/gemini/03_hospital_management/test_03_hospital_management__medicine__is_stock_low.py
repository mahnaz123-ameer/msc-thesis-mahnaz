import pytest
from medicine import is_stock_low

def test_stock_below_reorder_level():
    inventory = {
        "med_001": {"stock": 5, "reorder_level": 10}
    }
    assert is_stock_low(inventory, "med_001") is True

def test_stock_equal_to_reorder_level():
    inventory = {
        "med_002": {"stock": 10, "reorder_level": 10}
    }
    assert is_stock_low(inventory, "med_002") is True

def test_stock_above_reorder_level():
    inventory = {
        "med_003": {"stock": 15, "reorder_level": 10}
    }
    assert is_stock_low(inventory, "med_003") is False

def test_med_id_not_in_inventory():
    inventory = {
        "med_001": {"stock": 5, "reorder_level": 10}
    }
    assert is_stock_low(inventory, "non_existent_med") is False

def test_empty_inventory():
    inventory = {}
    assert is_stock_low(inventory, "med_001") is False

def test_zero_stock_and_zero_reorder_level():
    inventory = {
        "med_004": {"stock": 0, "reorder_level": 0}
    }
    assert is_stock_low(inventory, "med_004") is True

def test_negative_stock():
    inventory = {
        "med_005": {"stock": -2, "reorder_level": 5}
    }
    assert is_stock_low(inventory, "med_005") is True
