from product import get_low_stock_products
import json
import pytest


def test_get_low_stock_products_01_normal_example():
    result = get_low_stock_products(products={'PRO001': {'stock': 100}})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_low_stock_products_02_empty_products():
    result = get_low_stock_products(products={})
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_low_stock_products_03_none_input_products():
    with pytest.raises(AttributeError):
        get_low_stock_products(products=None)

def test_get_low_stock_products_04_unmatched_key_products():
    with pytest.raises(TypeError):
        get_low_stock_products(products={'__edge__': 1})

def test_get_low_stock_products_05_threshold():
    result = get_low_stock_products(products={'PRO001': {'stock': 100}}, threshold=75)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_low_stock_products_06_zero_threshold():
    result = get_low_stock_products(products={'PRO001': {'stock': 100}}, threshold=0)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_low_stock_products_07_one_threshold():
    result = get_low_stock_products(products={'PRO001': {'stock': 100}}, threshold=1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_low_stock_products_08_threshold():
    result = get_low_stock_products(products={'PRO001': {'stock': 100}}, threshold=100)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": {"stock": 100}}'

def test_get_low_stock_products_09_negative_threshold():
    result = get_low_stock_products(products={'PRO001': {'stock': 100}}, threshold=-1)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_low_stock_products_10_lower_boundary_threshold():
    result = get_low_stock_products(products={'PRO001': {'stock': 100}}, threshold=9)
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'
