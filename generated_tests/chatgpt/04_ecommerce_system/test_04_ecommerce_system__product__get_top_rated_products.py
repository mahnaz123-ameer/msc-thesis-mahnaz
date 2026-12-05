from product import get_top_rated_products
import json
import pytest


def test_get_top_rated_products_01_normal_example():
    result = get_top_rated_products(products={'PRO001': {'ratings': [4.5, 9.0, 4.5], 'active': True}})
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["PRO001", 6.0]]'

def test_get_top_rated_products_02_empty_products():
    result = get_top_rated_products(products={})
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_rated_products_03_none_input_products():
    with pytest.raises(TypeError):
        get_top_rated_products(products=None)

def test_get_top_rated_products_04_unmatched_key_products():
    with pytest.raises(TypeError):
        get_top_rated_products(products={'__edge__': 1})

def test_get_top_rated_products_05_top_n():
    result = get_top_rated_products(products={'PRO001': {'ratings': [4.5, 9.0, 4.5], 'active': True}}, top_n=5)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["PRO001", 6.0]]'

def test_get_top_rated_products_06_zero_top_n():
    result = get_top_rated_products(products={'PRO001': {'ratings': [4.5, 9.0, 4.5], 'active': True}}, top_n=0)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_rated_products_07_one_top_n():
    result = get_top_rated_products(products={'PRO001': {'ratings': [4.5, 9.0, 4.5], 'active': True}}, top_n=1)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["PRO001", 6.0]]'

def test_get_top_rated_products_08_top_n():
    result = get_top_rated_products(products={'PRO001': {'ratings': [4.5, 9.0, 4.5], 'active': True}}, top_n=100)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["PRO001", 6.0]]'

def test_get_top_rated_products_09_negative_top_n():
    result = get_top_rated_products(products={'PRO001': {'ratings': [4.5, 9.0, 4.5], 'active': True}}, top_n=-1)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[]'

def test_get_top_rated_products_10_lower_boundary_top_n():
    result = get_top_rated_products(products={'PRO001': {'ratings': [4.5, 9.0, 4.5], 'active': True}}, top_n=9)
    assert type(result).__name__ == 'list'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '[["PRO001", 6.0]]'
