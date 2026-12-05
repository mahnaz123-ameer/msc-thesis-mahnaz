from requests.utils import prepend_scheme_if_needed
import json
import pytest


def test_prepend_scheme_if_needed_01_normal_example():
    result = prepend_scheme_if_needed(url='example.com/path', new_scheme='http')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"http://example.com/path"'

def test_prepend_scheme_if_needed_02_example_url():
    result = prepend_scheme_if_needed(url='https://example.com', new_scheme='http')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"https://example.com"'

def test_prepend_scheme_if_needed_03_empty_string_url():
    result = prepend_scheme_if_needed(url='', new_scheme='http')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"http://"'

def test_prepend_scheme_if_needed_04_missing_value_url():
    result = prepend_scheme_if_needed(url='__missing__', new_scheme='http')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"http://__missing__"'

def test_prepend_scheme_if_needed_05_none_input_url():
    result = prepend_scheme_if_needed(url=None, new_scheme='http')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"http://"'

def test_prepend_scheme_if_needed_06_alternate_value_url():
    result = prepend_scheme_if_needed(url='example.com/path_edge', new_scheme='http')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"http://example.com/path_edge"'

def test_prepend_scheme_if_needed_07_example_new_scheme():
    result = prepend_scheme_if_needed(url='example.com/path', new_scheme='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello://example.com/path"'

def test_prepend_scheme_if_needed_08_new_scheme():
    result = prepend_scheme_if_needed(url='example.com/path', new_scheme='https')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"https://example.com/path"'

def test_prepend_scheme_if_needed_09_empty_string_new_scheme():
    result = prepend_scheme_if_needed(url='example.com/path', new_scheme='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"//example.com/path"'

def test_prepend_scheme_if_needed_10_missing_value_new_scheme():
    result = prepend_scheme_if_needed(url='example.com/path', new_scheme='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"__missing__://example.com/path"'
