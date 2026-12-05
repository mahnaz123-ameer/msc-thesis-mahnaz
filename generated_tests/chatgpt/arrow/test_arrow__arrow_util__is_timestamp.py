from arrow.util import is_timestamp
import json
import pytest


def test_is_timestamp_01_normal_example():
    result = is_timestamp(value=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_timestamp_02_empty_value_value():
    result = is_timestamp(value='')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_timestamp_03_zero_value_value():
    result = is_timestamp(value=0)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'
