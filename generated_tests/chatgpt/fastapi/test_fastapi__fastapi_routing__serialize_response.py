from fastapi.routing import serialize_response
import json
import pytest


def test_serialize_response_01_normal_example():
    result = serialize_response(response_content=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_serialize_response_02_empty_value_response_content():
    result = serialize_response(response_content='')
    assert type(result).__name__ == 'str'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '""'

def test_serialize_response_03_zero_value_response_content():
    result = serialize_response(response_content=0)
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_serialize_response_04_no_by_alias():
    result = serialize_response(response_content=None, by_alias=False)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_serialize_response_05_none_input_by_alias():
    result = serialize_response(response_content=None, by_alias=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_serialize_response_06_yes_exclude_unset():
    result = serialize_response(response_content=None, exclude_unset=True)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_serialize_response_07_none_input_exclude_unset():
    result = serialize_response(response_content=None, exclude_unset=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_serialize_response_08_yes_exclude_defaults():
    result = serialize_response(response_content=None, exclude_defaults=True)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_serialize_response_09_none_input_exclude_defaults():
    result = serialize_response(response_content=None, exclude_defaults=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_serialize_response_10_yes_exclude_none():
    result = serialize_response(response_content=None, exclude_none=True)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
