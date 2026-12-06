from attr.converters import to_bool
import json
import pytest


def test_to_bool_01_normal_example():
    result = to_bool(val='t')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_to_bool_02_from_the_library_s_tests_val():
    result = to_bool(val='yes')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_to_bool_03_from_the_library_s_tests_val():
    result = to_bool(val='on')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_to_bool_04_allowed_value_val():
    result = to_bool(val=True)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_to_bool_05_allowed_value_val():
    result = to_bool(val='true')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_to_bool_06_allowed_value_val():
    result = to_bool(val='y')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_to_bool_07_allowed_value_val():
    result = to_bool(val='1')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_to_bool_08_allowed_value_val():
    result = to_bool(val=False)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_to_bool_09_allowed_value_val():
    result = to_bool(val='false')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_to_bool_10_allowed_value_val():
    result = to_bool(val='f')
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'
