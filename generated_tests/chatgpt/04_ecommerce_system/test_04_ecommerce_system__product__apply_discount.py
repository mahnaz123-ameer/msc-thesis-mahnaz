from product import apply_discount
import json
import pytest


def test_apply_discount_01_normal_example():
    result = apply_discount(products={'PRO001': {'original_price': 250, 'price': 250}}, product_id='PRO001', discount_percent=10)
    assert type(result).__name__ == 'tuple'

def test_apply_discount_02_empty_products():
    result = apply_discount(products={}, product_id='PRO001', discount_percent=10)
    assert type(result).__name__ == 'tuple'

def test_apply_discount_03_none_input_products():
    with pytest.raises(TypeError):
        apply_discount(products=None, product_id='PRO001', discount_percent=10)

def test_apply_discount_04_unmatched_key_products():
    result = apply_discount(products={'__edge__': 1}, product_id='PRO001', discount_percent=10)
    assert type(result).__name__ == 'tuple'

def test_apply_discount_05_empty_string_product_id():
    result = apply_discount(products={'PRO001': {'original_price': 250, 'price': 250}}, product_id='', discount_percent=10)
    assert type(result).__name__ == 'tuple'

def test_apply_discount_06_missing_value_product_id():
    result = apply_discount(products={'PRO001': {'original_price': 250, 'price': 250}}, product_id='__missing__', discount_percent=10)
    assert type(result).__name__ == 'tuple'

def test_apply_discount_07_none_input_product_id():
    result = apply_discount(products={'PRO001': {'original_price': 250, 'price': 250}}, product_id=None, discount_percent=10)
    assert type(result).__name__ == 'tuple'

def test_apply_discount_08_alternate_value_product_id():
    result = apply_discount(products={'PRO001': {'original_price': 250, 'price': 250}}, product_id='PRO001_edge', discount_percent=10)
    assert type(result).__name__ == 'tuple'

def test_apply_discount_09_zero_discount_percent():
    result = apply_discount(products={'PRO001': {'original_price': 250, 'price': 250}}, product_id='PRO001', discount_percent=0)
    assert type(result).__name__ == 'tuple'

def test_apply_discount_10_one_discount_percent():
    result = apply_discount(products={'PRO001': {'original_price': 250, 'price': 250}}, product_id='PRO001', discount_percent=1)
    assert type(result).__name__ == 'tuple'
