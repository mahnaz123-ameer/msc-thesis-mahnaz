from inventory import remove_stock
import json
import pytest


def test_remove_stock_01_normal_example():
    result = remove_stock(inventory={'PRO001': {'main': 10}}, product_id='PRO001', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_remove_stock_02_empty_inventory():
    result = remove_stock(inventory={}, product_id='PRO001', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_remove_stock_03_none_input_inventory():
    with pytest.raises(TypeError):
        remove_stock(inventory=None, product_id='PRO001', quantity=2)

def test_remove_stock_04_unmatched_key_inventory():
    result = remove_stock(inventory={'__edge__': 1}, product_id='PRO001', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_remove_stock_05_empty_string_product_id():
    result = remove_stock(inventory={'PRO001': {'main': 10}}, product_id='', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_remove_stock_06_missing_value_product_id():
    result = remove_stock(inventory={'PRO001': {'main': 10}}, product_id='__missing__', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_remove_stock_07_none_input_product_id():
    result = remove_stock(inventory={'PRO001': {'main': 10}}, product_id=None, quantity=2)
    assert type(result).__name__ == 'tuple'

def test_remove_stock_08_alternate_value_product_id():
    result = remove_stock(inventory={'PRO001': {'main': 10}}, product_id='PRO001_edge', quantity=2)
    assert type(result).__name__ == 'tuple'

def test_remove_stock_09_zero_quantity():
    result = remove_stock(inventory={'PRO001': {'main': 10}}, product_id='PRO001', quantity=0)
    assert type(result).__name__ == 'tuple'

def test_remove_stock_10_one_quantity():
    result = remove_stock(inventory={'PRO001': {'main': 10}}, product_id='PRO001', quantity=1)
    assert type(result).__name__ == 'tuple'
