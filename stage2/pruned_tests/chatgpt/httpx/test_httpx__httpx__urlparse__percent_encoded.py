from httpx._urlparse import percent_encoded
import json
import pytest


def test_percent_encoded_01_normal_example():
    result = percent_encoded(string='hello world', safe='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world"'

def test_percent_encoded_02_empty_string_string():
    result = percent_encoded(string='', safe='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_percent_encoded_03_missing_value_string():
    result = percent_encoded(string='__missing__', safe='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"__missing__"'

def test_percent_encoded_04_none_input_string():
    with pytest.raises(AttributeError):
        percent_encoded(string=None, safe='hello')

def test_percent_encoded_05_alternate_value_string():
    result = percent_encoded(string='hello world_edge', safe='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world_edge"'

def test_percent_encoded_06_empty_string_safe():
    result = percent_encoded(string='hello world', safe='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world"'

def test_percent_encoded_07_missing_value_safe():
    result = percent_encoded(string='hello world', safe='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world"'

def test_percent_encoded_08_none_input_safe():
    with pytest.raises(TypeError):
        percent_encoded(string='hello world', safe=None)

def test_percent_encoded_09_alternate_value_safe():
    result = percent_encoded(string='hello world', safe='hello_edge')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello%20world"'

def test_percent_encoded_10_combined_boundary_inputs():
    result = percent_encoded(string='', safe='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'
