from inventory import get_low_stock_items
import json
import pytest


def test_get_low_stock_items_01_normal_example():
    result = get_low_stock_items(inventory={'PRO001': {}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": 0}'

def test_get_low_stock_items_02_empty_inventory():
    result = get_low_stock_items(inventory={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_low_stock_items_03_none_input_inventory():
    with pytest.raises(TypeError):
        get_low_stock_items(inventory=None)

def test_get_low_stock_items_04_unmatched_key_inventory():
    with pytest.raises(AttributeError):
        get_low_stock_items(inventory={'__edge__': 1})

def test_get_low_stock_items_05_threshold():
    result = get_low_stock_items(inventory={'PRO001': {}}, threshold=75)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": 0}'

def test_get_low_stock_items_06_zero_threshold():
    result = get_low_stock_items(inventory={'PRO001': {}}, threshold=0)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": 0}'

def test_get_low_stock_items_07_one_threshold():
    result = get_low_stock_items(inventory={'PRO001': {}}, threshold=1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": 0}'

def test_get_low_stock_items_08_threshold():
    result = get_low_stock_items(inventory={'PRO001': {}}, threshold=100)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": 0}'

def test_get_low_stock_items_09_negative_threshold():
    result = get_low_stock_items(inventory={'PRO001': {}}, threshold=-1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_low_stock_items_10_lower_boundary_threshold():
    result = get_low_stock_items(inventory={'PRO001': {}}, threshold=9)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": 0}'
