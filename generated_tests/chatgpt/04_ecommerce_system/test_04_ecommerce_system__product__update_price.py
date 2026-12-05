from product import update_price
import json
import pytest


def test_update_price_01_normal_example():
    result = update_price(products={'PRO001': {'price': 250}}, product_id='PRO001', new_price=250)
    assert type(result).__name__ == 'tuple'

def test_update_price_02_empty_products():
    result = update_price(products={}, product_id='PRO001', new_price=250)
    assert type(result).__name__ == 'tuple'

def test_update_price_03_none_input_products():
    with pytest.raises(TypeError):
        update_price(products=None, product_id='PRO001', new_price=250)

def test_update_price_04_unmatched_key_products():
    result = update_price(products={'__edge__': 1}, product_id='PRO001', new_price=250)
    assert type(result).__name__ == 'tuple'

def test_update_price_05_empty_string_product_id():
    result = update_price(products={'PRO001': {'price': 250}}, product_id='', new_price=250)
    assert type(result).__name__ == 'tuple'

def test_update_price_06_missing_value_product_id():
    result = update_price(products={'PRO001': {'price': 250}}, product_id='__missing__', new_price=250)
    assert type(result).__name__ == 'tuple'

def test_update_price_07_none_input_product_id():
    result = update_price(products={'PRO001': {'price': 250}}, product_id=None, new_price=250)
    assert type(result).__name__ == 'tuple'

def test_update_price_08_alternate_value_product_id():
    result = update_price(products={'PRO001': {'price': 250}}, product_id='PRO001_edge', new_price=250)
    assert type(result).__name__ == 'tuple'

def test_update_price_09_zero_new_price():
    result = update_price(products={'PRO001': {'price': 250}}, product_id='PRO001', new_price=0)
    assert type(result).__name__ == 'tuple'

def test_update_price_10_one_new_price():
    result = update_price(products={'PRO001': {'price': 250}}, product_id='PRO001', new_price=1)
    assert type(result).__name__ == 'tuple'
