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

def test_get_out_of_stock_items_additional_05_alternate_mapping_inventory():
    with pytest.raises(AttributeError):
        get_out_of_stock_items(inventory={'__case_0__': 0})

def test_get_out_of_stock_items_additional_06_alternate_mapping_inventory():
    with pytest.raises(AttributeError):
        get_out_of_stock_items(inventory={'__case_1__': 1})

def test_get_out_of_stock_items_additional_07_alternate_mapping_inventory():
    with pytest.raises(AttributeError):
        get_out_of_stock_items(inventory={'__case_2__': 2})

def test_get_out_of_stock_items_additional_08_alternate_mapping_inventory():
    with pytest.raises(AttributeError):
        get_out_of_stock_items(inventory={'__case_3__': 3})

def test_get_out_of_stock_items_additional_09_alternate_mapping_inventory():
    with pytest.raises(AttributeError):
        get_out_of_stock_items(inventory={'__case_4__': 4})

def test_get_out_of_stock_items_additional_10_alternate_mapping_inventory():
    with pytest.raises(AttributeError):
        get_out_of_stock_items(inventory={'__case_5__': 5})
