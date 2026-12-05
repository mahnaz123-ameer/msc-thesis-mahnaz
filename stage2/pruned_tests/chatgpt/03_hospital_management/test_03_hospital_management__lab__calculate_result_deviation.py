from lab import calculate_result_deviation
import json
import pytest


def test_calculate_result_deviation_01_normal_example():
    result = calculate_result_deviation(value=10, reference_range=[10, 11])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_result_deviation_02_zero_value():
    result = calculate_result_deviation(value=0, reference_range=[10, 11])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10'

def test_calculate_result_deviation_03_one_value():
    result = calculate_result_deviation(value=1, reference_range=[10, 11])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '9'

def test_calculate_result_deviation_04_value():
    result = calculate_result_deviation(value=100, reference_range=[10, 11])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '89'

def test_calculate_result_deviation_05_negative_value():
    result = calculate_result_deviation(value=-1, reference_range=[10, 11])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '11'

def test_calculate_result_deviation_06_lower_boundary_value():
    result = calculate_result_deviation(value=9, reference_range=[10, 11])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1'

def test_calculate_result_deviation_07_upper_boundary_value():
    result = calculate_result_deviation(value=11, reference_range=[10, 11])
    assert type(result).__name__ == 'int'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0'

def test_calculate_result_deviation_08_empty_reference_range():
    result = calculate_result_deviation(value=10, reference_range=[])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_result_deviation_09_none_input_reference_range():
    result = calculate_result_deviation(value=10, reference_range=None)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_result_deviation_10_single_element_reference_range():
    result = calculate_result_deviation(value=10, reference_range=[1])
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'
