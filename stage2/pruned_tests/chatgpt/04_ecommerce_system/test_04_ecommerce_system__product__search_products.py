from product import search_products
import json
import pytest


def test_search_products_01_normal_example():
    result = search_products(products={'PRO001': {'name': 'Alice', 'active': True}}, keyword='alice')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": {"name": "Alice", "active": true}}'

def test_search_products_02_empty_products():
    result = search_products(products={}, keyword='alice')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_products_03_none_input_products():
    with pytest.raises(AttributeError):
        search_products(products=None, keyword='alice')

def test_search_products_04_unmatched_key_products():
    with pytest.raises(TypeError):
        search_products(products={'__edge__': 1}, keyword='alice')

def test_search_products_05_empty_string_keyword():
    result = search_products(products={'PRO001': {'name': 'Alice', 'active': True}}, keyword='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": {"name": "Alice", "active": true}}'

def test_search_products_06_missing_value_keyword():
    result = search_products(products={'PRO001': {'name': 'Alice', 'active': True}}, keyword='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_products_07_none_input_keyword():
    with pytest.raises(AttributeError):
        search_products(products={'PRO001': {'name': 'Alice', 'active': True}}, keyword=None)

def test_search_products_08_alternate_value_keyword():
    result = search_products(products={'PRO001': {'name': 'Alice', 'active': True}}, keyword='alice_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_products_09_combined_boundary_inputs():
    result = search_products(products={}, keyword='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_products_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        search_products(products=None, keyword='alice_edge')
