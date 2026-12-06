from inventory import get_out_of_stock_items
import json
import pytest


def test_get_out_of_stock_items_01_normal_example():
    result = get_out_of_stock_items(inventory={'PRO001': {}})
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '["PRO001"]'

def test_get_out_of_stock_items_02_empty_inventory():
    result = get_out_of_stock_items(inventory={})
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_out_of_stock_items_03_none_input_inventory():
    with pytest.raises(TypeError):
        get_out_of_stock_items(inventory=None)

def test_get_out_of_stock_items_04_unmatched_key_inventory():
    with pytest.raises(AttributeError):
        get_out_of_stock_items(inventory={'__edge__': 1})






