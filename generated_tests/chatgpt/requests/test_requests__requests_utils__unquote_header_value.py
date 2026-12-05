from requests.utils import unquote_header_value
import json
import pytest


def test_unquote_header_value_01_normal_example():
    result = unquote_header_value(value='"\\\\Comp\\Res"')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"\\\\Comp\\\\Res"'

def test_unquote_header_value_02_example_value():
    result = unquote_header_value(value='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello"'

def test_unquote_header_value_03_empty_string_value():
    result = unquote_header_value(value='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_unquote_header_value_04_missing_value_value():
    result = unquote_header_value(value='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"__missing__"'

def test_unquote_header_value_05_none_input_value():
    result = unquote_header_value(value=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_unquote_header_value_06_alternate_value_value():
    result = unquote_header_value(value='"\\\\Comp\\Res"_edge')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"\\"\\\\\\\\Comp\\\\Res\\"_edge"'

def test_unquote_header_value_07_example_is_filename():
    result = unquote_header_value(value='"\\\\Comp\\Res"', is_filename=False)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"\\\\Comp\\\\Res"'

def test_unquote_header_value_08_none_input_is_filename():
    result = unquote_header_value(value='"\\\\Comp\\Res"', is_filename=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"\\\\Comp\\\\Res"'

def test_unquote_header_value_09_combined_boundary_inputs():
    result = unquote_header_value(value='hello', is_filename=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"hello"'

def test_unquote_header_value_10_combined_boundary_inputs():
    result = unquote_header_value(value='', is_filename=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'
