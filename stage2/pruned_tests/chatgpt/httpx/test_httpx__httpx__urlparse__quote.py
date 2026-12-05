from httpx._urlparse import quote
import json
import pytest


def test_quote_01_normal_example():
    result = quote(string='hello world', safe='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world"'

def test_quote_02_empty_string_string():
    result = quote(string='', safe='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_quote_03_missing_value_string():
    result = quote(string='__missing__', safe='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"__missing__"'

def test_quote_04_none_input_string():
    with pytest.raises(TypeError):
        quote(string=None, safe='hello')

def test_quote_05_alternate_value_string():
    result = quote(string='hello world_edge', safe='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world_edge"'

def test_quote_06_empty_string_safe():
    result = quote(string='hello world', safe='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world"'

def test_quote_07_missing_value_safe():
    result = quote(string='hello world', safe='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world"'

def test_quote_08_none_input_safe():
    with pytest.raises(TypeError):
        quote(string='hello world', safe=None)

def test_quote_09_alternate_value_safe():
    result = quote(string='hello world', safe='hello_edge')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world"'

def test_quote_10_combined_boundary_inputs():
    result = quote(string='', safe='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'
