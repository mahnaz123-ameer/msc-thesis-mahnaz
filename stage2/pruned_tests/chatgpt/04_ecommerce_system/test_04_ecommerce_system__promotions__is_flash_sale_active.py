from promotions import is_flash_sale_active
import json
import pytest


def test_is_flash_sale_active_01_normal_example():
    result = is_flash_sale_active(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10}}, sale_id='SAL001')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_flash_sale_active_02_empty_flash_sales():
    result = is_flash_sale_active(flash_sales={}, sale_id='SAL001')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_flash_sale_active_03_none_input_flash_sales():
    with pytest.raises(TypeError):
        is_flash_sale_active(flash_sales=None, sale_id='SAL001')

def test_is_flash_sale_active_04_unmatched_key_flash_sales():
    result = is_flash_sale_active(flash_sales={'__edge__': 1}, sale_id='SAL001')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_flash_sale_active_05_empty_string_sale_id():
    result = is_flash_sale_active(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10}}, sale_id='')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_flash_sale_active_06_missing_value_sale_id():
    result = is_flash_sale_active(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10}}, sale_id='__missing__')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_flash_sale_active_07_none_input_sale_id():
    result = is_flash_sale_active(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10}}, sale_id=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_flash_sale_active_08_alternate_value_sale_id():
    result = is_flash_sale_active(flash_sales={'SAL001': {'active': True, 'sold': 10, 'stock_limit': 10}}, sale_id='SAL001_edge')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_flash_sale_active_09_combined_boundary_inputs():
    result = is_flash_sale_active(flash_sales={}, sale_id='__missing__')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_flash_sale_active_10_combined_boundary_inputs():
    with pytest.raises(TypeError):
        is_flash_sale_active(flash_sales=None, sale_id='SAL001_edge')
