from library import search_by_author
import json
import pytest


def test_search_by_author_01_normal_example():
    result = search_by_author(catalog={'CI001': {'author': 'sample'}}, author='sample')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"CI001": {"author": "sample"}}'

def test_search_by_author_02_empty_catalog():
    result = search_by_author(catalog={}, author='sample')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_author_03_none_input_catalog():
    with pytest.raises(AttributeError):
        search_by_author(catalog=None, author='sample')

def test_search_by_author_04_unmatched_key_catalog():
    with pytest.raises(TypeError):
        search_by_author(catalog={'__edge__': 1}, author='sample')

def test_search_by_author_05_empty_string_author():
    result = search_by_author(catalog={'CI001': {'author': 'sample'}}, author='')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{"CI001": {"author": "sample"}}'

def test_search_by_author_06_missing_value_author():
    result = search_by_author(catalog={'CI001': {'author': 'sample'}}, author='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_author_07_none_input_author():
    with pytest.raises(AttributeError):
        search_by_author(catalog={'CI001': {'author': 'sample'}}, author=None)

def test_search_by_author_08_alternate_value_author():
    result = search_by_author(catalog={'CI001': {'author': 'sample'}}, author='sample_edge')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_author_09_combined_boundary_inputs():
    result = search_by_author(catalog={}, author='__missing__')
    assert type(result).__name__ == 'dict'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '{}'

def test_search_by_author_10_combined_boundary_inputs():
    with pytest.raises(AttributeError):
        search_by_author(catalog=None, author='sample_edge')
