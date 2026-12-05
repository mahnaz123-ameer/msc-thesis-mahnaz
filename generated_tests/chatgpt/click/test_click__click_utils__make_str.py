from click.utils import make_str
import json
import pytest


def test_make_str_01_normal_example():
    result = make_str(value=None)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"None"'

def test_make_str_02_empty_value_value():
    result = make_str(value='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_make_str_03_zero_value_value():
    result = make_str(value=0)
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '"0"'

def test_make_str_additional_04_edge_value_value():
    result = make_str(value=1)
    assert type(result).__name__ == 'str'

def test_make_str_additional_05_edge_value_value():
    result = make_str(value=[])
    assert type(result).__name__ == 'str'

def test_make_str_additional_06_edge_value_value():
    result = make_str(value={})
    assert type(result).__name__ == 'str'

def test_make_str_edge_07():
    result = make_str(value=-1)
    assert type(result).__name__ == 'str'


def test_make_str_edge_08():
    result = make_str(value=1.5)
    assert type(result).__name__ == 'str'


def test_make_str_edge_09():
    result = make_str(value=True)
    assert type(result).__name__ == 'str'


def test_make_str_edge_10():
    result = make_str(value=False)
    assert type(result).__name__ == 'str'
