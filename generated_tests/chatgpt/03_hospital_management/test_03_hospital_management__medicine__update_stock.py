from medicine import update_stock
import json
import pytest


def test_update_stock_01_normal_example():
    result = update_stock(inventory={'MED001': {'stock': 100}}, med_id='MED001', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_update_stock_02_empty_inventory():
    result = update_stock(inventory={}, med_id='MED001', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_update_stock_03_none_input_inventory():
    with pytest.raises(TypeError):
        update_stock(inventory=None, med_id='MED001', quantity=2)

def test_update_stock_04_unmatched_key_inventory():
    result = update_stock(inventory={'__edge__': 1}, med_id='MED001', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_update_stock_05_empty_string_med_id():
    result = update_stock(inventory={'MED001': {'stock': 100}}, med_id='', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_update_stock_06_missing_value_med_id():
    result = update_stock(inventory={'MED001': {'stock': 100}}, med_id='__missing__', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_update_stock_07_none_input_med_id():
    result = update_stock(inventory={'MED001': {'stock': 100}}, med_id=None, quantity=2)
    assert type(result).__name__ == 'tuple'

def test_update_stock_08_alternate_value_med_id():
    result = update_stock(inventory={'MED001': {'stock': 100}}, med_id='MED001_edge', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_update_stock_09_zero_quantity():
    result = update_stock(inventory={'MED001': {'stock': 100}}, med_id='MED001', quantity=0)
    assert type(result).__name__ == 'tuple'

def test_update_stock_10_one_quantity():
    result = update_stock(inventory={'MED001': {'stock': 100}}, med_id='MED001', quantity=1)
    assert type(result).__name__ == 'tuple'
