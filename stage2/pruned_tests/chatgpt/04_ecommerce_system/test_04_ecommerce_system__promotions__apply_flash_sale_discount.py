from promotions import apply_flash_sale_discount
import json
import pytest


def test_apply_flash_sale_discount_01_normal_example():
    result = apply_flash_sale_discount(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10, 'discount': 10}}, sale_id='SAL001', original_price=250)
    assert type(result).__name__ == 'tuple'

def test_apply_flash_sale_discount_02_empty_flash_sales():
    result = apply_flash_sale_discount(flash_sales={}, sale_id='SAL001', original_price=250)
    assert type(result).__name__ == 'tuple'

def test_apply_flash_sale_discount_03_none_input_flash_sales():
    with pytest.raises(TypeError):
        apply_flash_sale_discount(flash_sales=None, sale_id='SAL001', original_price=250)

def test_apply_flash_sale_discount_04_unmatched_key_flash_sales():
    result = apply_flash_sale_discount(flash_sales={'__edge__': 1}, sale_id='SAL001', original_price=250)
    assert type(result).__name__ == 'tuple'

def test_apply_flash_sale_discount_05_empty_string_sale_id():
    result = apply_flash_sale_discount(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10, 'discount': 10}}, sale_id='', original_price=250)
    assert type(result).__name__ == 'tuple'

def test_apply_flash_sale_discount_06_missing_value_sale_id():
    result = apply_flash_sale_discount(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10, 'discount': 10}}, sale_id='__missing__', original_price=250)
    assert type(result).__name__ == 'tuple'

def test_apply_flash_sale_discount_07_none_input_sale_id():
    result = apply_flash_sale_discount(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10, 'discount': 10}}, sale_id=None, original_price=250)
    assert type(result).__name__ == 'tuple'

def test_apply_flash_sale_discount_08_alternate_value_sale_id():
    result = apply_flash_sale_discount(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10, 'discount': 10}}, sale_id='SAL001_edge', original_price=250)
    assert type(result).__name__ == 'tuple'

def test_apply_flash_sale_discount_09_zero_original_price():
    result = apply_flash_sale_discount(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10, 'discount': 10}}, sale_id='SAL001', original_price=0)
    assert type(result).__name__ == 'tuple'

def test_apply_flash_sale_discount_10_one_original_price():
    result = apply_flash_sale_discount(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10, 'discount': 10}}, sale_id='SAL001', original_price=1)
    assert type(result).__name__ == 'tuple'
