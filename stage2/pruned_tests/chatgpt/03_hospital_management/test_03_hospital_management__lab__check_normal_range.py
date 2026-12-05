from lab import check_normal_range
import json
import pytest


def test_check_normal_range_01_normal_example():
    result = check_normal_range(value=10, reference_range=[10, 11])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_check_normal_range_02_zero_value():
    result = check_normal_range(value=0, reference_range=[10, 11])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_check_normal_range_03_one_value():
    result = check_normal_range(value=1, reference_range=[10, 11])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_check_normal_range_04_value():
    result = check_normal_range(value=100, reference_range=[10, 11])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_check_normal_range_05_negative_value():
    result = check_normal_range(value=-1, reference_range=[10, 11])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_check_normal_range_06_lower_boundary_value():
    result = check_normal_range(value=9, reference_range=[10, 11])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'false'

def test_check_normal_range_07_upper_boundary_value():
    result = check_normal_range(value=11, reference_range=[10, 11])
    assert type(result).__name__ == 'bool'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'true'

def test_check_normal_range_08_empty_reference_range():
    result = check_normal_range(value=10, reference_range=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_check_normal_range_09_none_input_reference_range():
    result = check_normal_range(value=10, reference_range=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_check_normal_range_10_single_element_reference_range():
    result = check_normal_range(value=10, reference_range=[1])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
