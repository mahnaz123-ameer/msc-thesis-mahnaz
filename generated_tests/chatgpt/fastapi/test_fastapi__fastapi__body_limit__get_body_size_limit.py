from fastapi._body_limit import get_body_size_limit
import json
import pytest


def test_get_body_size_limit_01_normal_example():
    result = get_body_size_limit()
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_get_body_size_limit_02_one_value_limits():
    result = get_body_size_limit('hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello"'

def test_get_body_size_limit_03_two_values_limits():
    result = get_body_size_limit('hello', 'world')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello"'

def test_get_body_size_limit_04_single_element_limits():
    result = get_body_size_limit(1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_get_body_size_limit_05_duplicate_elements_limits():
    result = get_body_size_limit(1, 1)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_get_body_size_limit_additional_06_edge_collection_limits():
    result = get_body_size_limit(2)
    assert type(result).__name__ == 'int'

def test_get_body_size_limit_additional_07_edge_collection_limits():
    result = get_body_size_limit('x')
    assert type(result).__name__ == 'str'

def test_get_body_size_limit_additional_08_edge_collection_limits():
    result = get_body_size_limit('x', 'y')
    assert type(result).__name__ == 'str'

def test_get_body_size_limit_additional_09_edge_collection_limits():
    result = get_body_size_limit(0)
    assert type(result).__name__ == 'int'

def test_get_body_size_limit_additional_10_edge_collection_limits():
    result = get_body_size_limit('missing')
    assert type(result).__name__ == 'str'
