from product import update_stock
import json
import pytest


def test_update_stock_01_normal_example():
    result = update_stock(products={'PRO001': {'stock': 100}}, product_id='PRO001', quantity_change=10)
    assert type(result).__name__ == 'tuple'

def test_update_stock_02_empty_products():
    result = update_stock(products={}, product_id='PRO001', quantity_change=10)
    assert type(result).__name__ == 'tuple'

def test_update_stock_03_none_input_products():
    with pytest.raises(TypeError):
        update_stock(products=None, product_id='PRO001', quantity_change=10)

def test_update_stock_04_unmatched_key_products():
    result = update_stock(products={'__edge__': 1}, product_id='PRO001', quantity_change=10)
    assert type(result).__name__ == 'tuple'

def test_update_stock_05_empty_string_product_id():
    result = update_stock(products={'PRO001': {'stock': 100}}, product_id='', quantity_change=10)
    assert type(result).__name__ == 'tuple'


def test_update_stock_07_none_input_product_id():
    result = update_stock(products={'PRO001': {'stock': 100}}, product_id=None, quantity_change=10)
    assert type(result).__name__ == 'tuple'



