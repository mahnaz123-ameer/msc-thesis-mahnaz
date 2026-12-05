from black.handle_ipynb_magics import get_token
import json
import pytest


def test_get_token_01_normal_example():
    result = get_token(src='x = 1\n', magic='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"b\\"fe\\""'

def test_get_token_02_empty_string_src():
    result = get_token(src='', magic='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"b\\"5e\\""'

def test_get_token_03_missing_value_src():
    result = get_token(src='__missing__', magic='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"b\\"87\\""'

def test_get_token_04_none_input_src():
    with pytest.raises(TypeError):
        get_token(src=None, magic='hello')

def test_get_token_05_alternate_value_src():
    result = get_token(src='x = 1\n_edge', magic='hello')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"b\\"08\\""'

def test_get_token_06_empty_string_magic():
    with pytest.raises(AssertionError):
        get_token(src='x = 1\n', magic='')

def test_get_token_07_missing_value_magic():
    result = get_token(src='x = 1\n', magic='__missing__')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"b\\"21174db4\\""'

def test_get_token_08_none_input_magic():
    with pytest.raises(AssertionError):
        get_token(src='x = 1\n', magic=None)

def test_get_token_09_alternate_value_magic():
    result = get_token(src='x = 1\n', magic='hello_edge')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"b\\"50cd77d\\""'

def test_get_token_10_example_existing_tokens():
    result = get_token(src='x = 1\n', magic='hello', existing_tokens=[])
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"b\\"19\\""'
