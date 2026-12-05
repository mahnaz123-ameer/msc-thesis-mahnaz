from requests._internal_utils import unicode_is_ascii
import json
import pytest


def test_unicode_is_ascii_01_normal_example():
    result = unicode_is_ascii(u_string='test')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_unicode_is_ascii_02_example_u_string():
    result = unicode_is_ascii(u_string='hello')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_unicode_is_ascii_03_u_string():
    result = unicode_is_ascii(u_string='hello world')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_unicode_is_ascii_04_empty_string_u_string():
    result = unicode_is_ascii(u_string='')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_unicode_is_ascii_05_missing_value_u_string():
    result = unicode_is_ascii(u_string='__missing__')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_unicode_is_ascii_06_none_input_u_string():
    with pytest.raises(AssertionError):
        unicode_is_ascii(u_string=None)

def test_unicode_is_ascii_07_alternate_value_u_string():
    result = unicode_is_ascii(u_string='test_edge')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_unicode_is_ascii_additional_08_edge_string_u_string():
    result = unicode_is_ascii(u_string='edge')
    assert type(result).__name__ == 'bool'

def test_unicode_is_ascii_additional_09_edge_string_u_string():
    result = unicode_is_ascii(u_string='unknown')
    assert type(result).__name__ == 'bool'

def test_unicode_is_ascii_additional_10_edge_string_u_string():
    result = unicode_is_ascii(u_string='x')
    assert type(result).__name__ == 'bool'
