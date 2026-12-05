from library import search_by_category
import json
import pytest


def test_search_by_category_01_normal_example():
    result = search_by_category(catalog={'CI001': {'category': 'general'}}, category='general')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"CI001": {"category": "general"}}'

def test_search_by_category_02_empty_catalog():
    result = search_by_category(catalog={}, category='general')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_category_03_none_input_catalog():
    with pytest.raises(AttributeError):
        search_by_category(catalog=None, category='general')

def test_search_by_category_04_unmatched_key_catalog():
    with pytest.raises(TypeError):
        search_by_category(catalog={'__edge__': 1}, category='general')

def test_search_by_category_05_empty_string_category():
    result = search_by_category(catalog={'CI001': {'category': 'general'}}, category='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_category_06_missing_value_category():
    result = search_by_category(catalog={'CI001': {'category': 'general'}}, category='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_category_07_none_input_category():
    with pytest.raises(AttributeError):
        search_by_category(catalog={'CI001': {'category': 'general'}}, category=None)

def test_search_by_category_08_alternate_value_category():
    result = search_by_category(catalog={'CI001': {'category': 'general'}}, category='general_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_category_09_combined_boundary_inputs():
    result = search_by_category(catalog={}, category='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_category_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        search_by_category(catalog=None, category='general_edge')
