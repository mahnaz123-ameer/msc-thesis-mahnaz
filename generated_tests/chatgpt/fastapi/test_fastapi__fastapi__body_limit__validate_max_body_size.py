from fastapi._body_limit import validate_max_body_size
import json
import pytest


def test_validate_max_body_size_01_normal_example():
    result = validate_max_body_size(max_body_size=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_validate_max_body_size_02_nothing_none_max_body_size():
    result = validate_max_body_size(max_body_size=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_validate_max_body_size_03_zero_max_body_size():
    result = validate_max_body_size(max_body_size=0)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_validate_max_body_size_04_one_max_body_size():
    result = validate_max_body_size(max_body_size=1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_validate_max_body_size_05_max_body_size():
    result = validate_max_body_size(max_body_size=100)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_validate_max_body_size_06_negative_max_body_size():
    with pytest.raises(ValueError):
        validate_max_body_size(max_body_size=-1)

def test_validate_max_body_size_07_lower_boundary_max_body_size():
    result = validate_max_body_size(max_body_size=9)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_validate_max_body_size_08_upper_boundary_max_body_size():
    result = validate_max_body_size(max_body_size=11)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_validate_max_body_size_additional_09_boundary_value_max_body_size():
    result = validate_max_body_size(max_body_size=2)
    assert type(result).__name__ == 'NoneType'

def test_validate_max_body_size_additional_10_boundary_value_max_body_size():
    result = validate_max_body_size(max_body_size=3)
    assert type(result).__name__ == 'NoneType'
