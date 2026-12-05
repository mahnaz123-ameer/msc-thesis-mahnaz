from fastapi.utils import is_body_allowed_for_status_code
import json
import pytest


def test_is_body_allowed_for_status_code_01_normal_example():
    result = is_body_allowed_for_status_code(status_code=1)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_body_allowed_for_status_code_02_nothing_none_status_code():
    result = is_body_allowed_for_status_code(status_code=None)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_is_body_allowed_for_status_code_03_zero_status_code():
    result = is_body_allowed_for_status_code(status_code=0)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_body_allowed_for_status_code_04_status_code():
    result = is_body_allowed_for_status_code(status_code=10)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_body_allowed_for_status_code_05_status_code():
    result = is_body_allowed_for_status_code(status_code=100)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_body_allowed_for_status_code_06_negative_status_code():
    result = is_body_allowed_for_status_code(status_code=-1)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_body_allowed_for_status_code_07_upper_boundary_status_code():
    result = is_body_allowed_for_status_code(status_code=2)
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_is_body_allowed_for_status_code_additional_08_boundary_value_status_code():
    result = is_body_allowed_for_status_code(status_code=3)
    assert type(result).__name__ == 'bool'

def test_is_body_allowed_for_status_code_additional_09_boundary_value_status_code():
    result = is_body_allowed_for_status_code(status_code=7)
    assert type(result).__name__ == 'bool'

def test_is_body_allowed_for_status_code_additional_10_boundary_value_status_code():
    result = is_body_allowed_for_status_code(status_code=1000)
    assert type(result).__name__ == 'bool'
