from requests.utils import guess_filename
import json
import pytest


def test_guess_filename_01_normal_example():
    result = guess_filename(obj=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_guess_filename_02_empty_value_obj():
    result = guess_filename(obj='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_guess_filename_03_zero_value_obj():
    result = guess_filename(obj=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_guess_filename_additional_04_edge_value_obj():
    result = guess_filename(obj=1)
    assert type(result).__name__ == 'NoneType'

def test_guess_filename_additional_05_edge_value_obj():
    result = guess_filename(obj=[])
    assert type(result).__name__ == 'NoneType'

def test_guess_filename_additional_06_edge_value_obj():
    result = guess_filename(obj={})
    assert type(result).__name__ == 'NoneType'

def test_guess_filename_edge_07():
    result = guess_filename(obj=-1)
    assert type(result).__name__ == 'NoneType'


def test_guess_filename_edge_08():
    result = guess_filename(obj=1.5)
    assert type(result).__name__ == 'NoneType'


def test_guess_filename_edge_09():
    result = guess_filename(obj=True)
    assert type(result).__name__ == 'NoneType'


def test_guess_filename_edge_10():
    result = guess_filename(obj=False)
    assert type(result).__name__ == 'NoneType'
