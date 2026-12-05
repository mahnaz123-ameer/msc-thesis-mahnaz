import pytest
from medicine import get_low_stock_medicines


def test_get_low_stock_medicines_mixed():
    inventory = {
        "M1": {"name": "Paracetamol", "stock": 5, "reorder_level": 10},
        "M2": {"name": "Ibuprofen", "stock": 25, "reorder_level": 10},
        "M3": {"name": "Amoxicillin", "stock": 10, "reorder_level": 10},
    }
    result = get_low_stock_medicines(inventory)
    assert result == {
        "M1": {"name": "Paracetamol", "stock": 5, "reorder_level": 10},
        "M3": {"name": "Amoxicillin", "stock": 10, "reorder_level": 10},
    }


def test_get_low_stock_medicines_none_low():
    inventory = {
        "M1": {"name": "Paracetamol", "stock": 50, "reorder_level": 10},
        "M2": {"name": "Ibuprofen", "stock": 11, "reorder_level": 10},
    }
    assert get_low_stock_medicines(inventory) == {}


def test_get_low_stock_medicines_zero_and_negative_stock():
    inventory = {
        "M1": {"name": "Zero", "stock": 0, "reorder_level": 0},
        "M2": {"name": "Negative", "stock": -2, "reorder_level": 0},
    }
    assert get_low_stock_medicines(inventory) == inventory


def test_get_low_stock_medicines_empty_inventory():
    assert get_low_stock_medicines({}) == {}


def test_get_low_stock_medicines_invalid_inputs():
    with pytest.raises(AttributeError):
        get_low_stock_medicines(None)
    with pytest.raises(KeyError):
        get_low_stock_medicines({"M1": {"stock": 5}})
    with pytest.raises(TypeError):
        get_low_stock_medicines({"M1": {"stock": "5", "reorder_level": 10}})
