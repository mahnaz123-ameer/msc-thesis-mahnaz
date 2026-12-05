from promotions import create_flash_sale
import json
import pytest


def test_create_flash_sale_01_normal_example():
    result = create_flash_sale(flash_sales={}, sale_id='SAL001', product_ids=['PRO001'], discount_percent=10, stock_limit=10)
    assert type(result).__name__ == 'tuple'

def test_create_flash_sale_02_none_input_flash_sales():
    with pytest.raises(TypeError):
        create_flash_sale(flash_sales=None, sale_id='SAL001', product_ids=['PRO001'], discount_percent=10, stock_limit=10)

def test_create_flash_sale_03_unmatched_key_flash_sales():
    result = create_flash_sale(flash_sales={'__edge__': 1}, sale_id='SAL001', product_ids=['PRO001'], discount_percent=10, stock_limit=10)
    assert type(result).__name__ == 'tuple'

def test_create_flash_sale_04_empty_string_sale_id():
    result = create_flash_sale(flash_sales={}, sale_id='', product_ids=['PRO001'], discount_percent=10, stock_limit=10)
    assert type(result).__name__ == 'tuple'

def test_create_flash_sale_05_missing_value_sale_id():
    result = create_flash_sale(flash_sales={}, sale_id='__missing__', product_ids=['PRO001'], discount_percent=10, stock_limit=10)
    assert type(result).__name__ == 'tuple'

def test_create_flash_sale_06_none_input_sale_id():
    result = create_flash_sale(flash_sales={}, sale_id=None, product_ids=['PRO001'], discount_percent=10, stock_limit=10)
    assert type(result).__name__ == 'tuple'

def test_create_flash_sale_07_alternate_value_sale_id():
    result = create_flash_sale(flash_sales={}, sale_id='SAL001_edge', product_ids=['PRO001'], discount_percent=10, stock_limit=10)
    assert type(result).__name__ == 'tuple'

def test_create_flash_sale_08_empty_list_product_ids():
    result = create_flash_sale(flash_sales={}, sale_id='SAL001', product_ids=[], discount_percent=10, stock_limit=10)
    assert type(result).__name__ == 'tuple'

def test_create_flash_sale_09_list_of_numbers_product_ids():
    result = create_flash_sale(flash_sales={}, sale_id='SAL001', product_ids=[1, 2, 3], discount_percent=10, stock_limit=10)
    assert type(result).__name__ == 'tuple'

def test_create_flash_sale_10_list_of_texts_product_ids():
    result = create_flash_sale(flash_sales={}, sale_id='SAL001', product_ids=['a', 'b'], discount_percent=10, stock_limit=10)
    assert type(result).__name__ == 'tuple'
