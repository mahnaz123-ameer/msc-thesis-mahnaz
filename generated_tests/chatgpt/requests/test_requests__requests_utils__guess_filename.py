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
