from medicine import get_low_stock_medicines
import json
import pytest


def test_get_low_stock_medicines_01_normal_example():
    result = get_low_stock_medicines(inventory={'II001': {'stock': 100, 'reorder_level': 1}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_low_stock_medicines_02_empty_inventory():
    result = get_low_stock_medicines(inventory={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_low_stock_medicines_03_none_input_inventory():
    with pytest.raises(AttributeError):
        get_low_stock_medicines(inventory=None)

def test_get_low_stock_medicines_04_unmatched_key_inventory():
    with pytest.raises(TypeError):
        get_low_stock_medicines(inventory={'__edge__': 1})






