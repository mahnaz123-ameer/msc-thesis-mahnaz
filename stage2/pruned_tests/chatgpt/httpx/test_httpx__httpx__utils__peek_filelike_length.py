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

def test_peek_filelike_length_additional_04_edge_value_stream():
    result = peek_filelike_length(stream=1)
    assert type(result).__name__ == 'NoneType'

def test_peek_filelike_length_additional_05_edge_value_stream():
    result = peek_filelike_length(stream=[])
    assert type(result).__name__ == 'NoneType'

def test_peek_filelike_length_additional_06_edge_value_stream():
    result = peek_filelike_length(stream={})
    assert type(result).__name__ == 'NoneType'

def test_peek_filelike_length_edge_07():
    result = peek_filelike_length(stream=-1)
    assert type(result).__name__ == 'NoneType'


def test_peek_filelike_length_edge_08():
    result = peek_filelike_length(stream=1.5)
    assert type(result).__name__ == 'NoneType'


def test_peek_filelike_length_edge_09():
    result = peek_filelike_length(stream=True)
    assert type(result).__name__ == 'NoneType'


def test_peek_filelike_length_edge_10():
    result = peek_filelike_length(stream=False)
    assert type(result).__name__ == 'NoneType'
