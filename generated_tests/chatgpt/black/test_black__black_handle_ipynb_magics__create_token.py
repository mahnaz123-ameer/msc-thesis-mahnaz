from black.handle_ipynb_magics import create_token
import json
import pytest


def test_create_token_01_normal_example():
    result = create_token(n_chars=1)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"g"'

def test_create_token_02_zero_n_chars():
    with pytest.raises(AssertionError):
        create_token(n_chars=0)

def test_create_token_03_n_chars():
    result = create_token(n_chars=10)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"b\\"7f2f67f\\""'

def test_create_token_04_n_chars():
    result = create_token(n_chars=100)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"b\\"0d5e142ff8e9fa357f3bc66055020d47f7002b5b55ba8aea5622b9c6ed672770d32ad079e85186aea90912c549b6a0cc7\\""'

def test_create_token_05_negative_n_chars():
    with pytest.raises(AssertionError):
        create_token(n_chars=-1)

def test_create_token_06_upper_boundary_n_chars():
    result = create_token(n_chars=2)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"_p"'
