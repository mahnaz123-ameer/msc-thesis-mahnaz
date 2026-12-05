from httpx._utils import peek_filelike_length
import json
import pytest


def test_peek_filelike_length_01_normal_example():
    result = peek_filelike_length(stream=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_peek_filelike_length_02_empty_value_stream():
    result = peek_filelike_length(stream='')
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_peek_filelike_length_03_zero_value_stream():
    result = peek_filelike_length(stream=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
