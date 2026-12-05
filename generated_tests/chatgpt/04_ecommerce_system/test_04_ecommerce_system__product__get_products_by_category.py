from product import get_products_by_category
import json
import pytest


def test_get_products_by_category_01_normal_example():
    result = get_products_by_category(products={'PRO001': {'active': True, 'category': 'general'}}, category='general')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"PRO001": {"active": true, "category": "general"}}'

def test_get_products_by_category_02_empty_products():
    result = get_products_by_category(products={}, category='general')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_products_by_category_03_none_input_products():
    with pytest.raises(AttributeError):
        get_products_by_category(products=None, category='general')

def test_get_products_by_category_04_unmatched_key_products():
    with pytest.raises(TypeError):
        get_products_by_category(products={'__edge__': 1}, category='general')

def test_get_products_by_category_05_empty_string_category():
    result = get_products_by_category(products={'PRO001': {'active': True, 'category': 'general'}}, category='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_products_by_category_06_missing_value_category():
    result = get_products_by_category(products={'PRO001': {'active': True, 'category': 'general'}}, category='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_products_by_category_07_none_input_category():
    with pytest.raises(AttributeError):
        get_products_by_category(products={'PRO001': {'active': True, 'category': 'general'}}, category=None)

def test_get_products_by_category_08_alternate_value_category():
    result = get_products_by_category(products={'PRO001': {'active': True, 'category': 'general'}}, category='general_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_products_by_category_09_combined_boundary_inputs():
    result = get_products_by_category(products={}, category='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_get_products_by_category_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        get_products_by_category(products=None, category='general_edge')
