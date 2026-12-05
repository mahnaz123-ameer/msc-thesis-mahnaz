from library import search_by_title
import json
import pytest


def test_search_by_title_01_normal_example():
    result = search_by_title(catalog={'CI001': {'title': 'Sample title'}}, keyword='alice')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_title_02_empty_catalog():
    result = search_by_title(catalog={}, keyword='alice')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_title_03_none_input_catalog():
    with pytest.raises(AttributeError):
        search_by_title(catalog=None, keyword='alice')

def test_search_by_title_04_unmatched_key_catalog():
    with pytest.raises(TypeError):
        search_by_title(catalog={'__edge__': 1}, keyword='alice')

def test_search_by_title_05_empty_string_keyword():
    result = search_by_title(catalog={'CI001': {'title': 'Sample title'}}, keyword='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"CI001": {"title": "Sample title"}}'

def test_search_by_title_06_missing_value_keyword():
    result = search_by_title(catalog={'CI001': {'title': 'Sample title'}}, keyword='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_title_07_none_input_keyword():
    with pytest.raises(AttributeError):
        search_by_title(catalog={'CI001': {'title': 'Sample title'}}, keyword=None)

def test_search_by_title_08_alternate_value_keyword():
    result = search_by_title(catalog={'CI001': {'title': 'Sample title'}}, keyword='alice_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_title_09_combined_boundary_inputs():
    result = search_by_title(catalog={}, keyword='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_title_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        search_by_title(catalog=None, keyword='alice_edge')
