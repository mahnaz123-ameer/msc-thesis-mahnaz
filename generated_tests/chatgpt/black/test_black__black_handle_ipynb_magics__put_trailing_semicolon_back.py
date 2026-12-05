from black.handle_ipynb_magics import put_trailing_semicolon_back
import json
import pytest


def test_put_trailing_semicolon_back_01_normal_example():
    result = put_trailing_semicolon_back(src='x = 1\n', has_trailing_semicolon=True)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"x = 1;\\n"'

def test_put_trailing_semicolon_back_02_empty_string_src():
    with pytest.raises(AssertionError):
        put_trailing_semicolon_back(src='', has_trailing_semicolon=True)

def test_put_trailing_semicolon_back_03_missing_value_src():
    result = put_trailing_semicolon_back(src='__missing__', has_trailing_semicolon=True)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"__missing__;"'

def test_put_trailing_semicolon_back_04_none_input_src():
    with pytest.raises(AssertionError):
        put_trailing_semicolon_back(src=None, has_trailing_semicolon=True)

def test_put_trailing_semicolon_back_05_alternate_value_src():
    result = put_trailing_semicolon_back(src='x = 1\n_edge', has_trailing_semicolon=True)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"x = 1\\n_edge;"'

def test_put_trailing_semicolon_back_06_no_has_trailing_semicolon():
    result = put_trailing_semicolon_back(src='x = 1\n', has_trailing_semicolon=False)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"x = 1\\n"'

def test_put_trailing_semicolon_back_07_none_input_has_trailing_semicolon():
    result = put_trailing_semicolon_back(src='x = 1\n', has_trailing_semicolon=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"x = 1\\n"'

def test_put_trailing_semicolon_back_08_combined_boundary_inputs():
    result = put_trailing_semicolon_back(src='', has_trailing_semicolon=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_put_trailing_semicolon_back_09_combined_boundary_inputs():
    result = put_trailing_semicolon_back(src='__missing__', has_trailing_semicolon=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"__missing__"'

def test_put_trailing_semicolon_back_10_combined_boundary_inputs():
    result = put_trailing_semicolon_back(src=None, has_trailing_semicolon=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
