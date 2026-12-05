from interest import calculate_real_interest_rate
import json
import pytest


def test_calculate_real_interest_rate_01_normal_example():
    result = calculate_real_interest_rate(nominal_rate=5.5, inflation_rate=5.5)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_real_interest_rate_02_zero_nominal_rate():
    result = calculate_real_interest_rate(nominal_rate=0, inflation_rate=5.5)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '-5.2133'

def test_calculate_real_interest_rate_03_one_nominal_rate():
    result = calculate_real_interest_rate(nominal_rate=1, inflation_rate=5.5)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '-4.2654'

def test_calculate_real_interest_rate_04_nominal_rate():
    result = calculate_real_interest_rate(nominal_rate=10, inflation_rate=5.5)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '4.2654'

def test_calculate_real_interest_rate_05_nominal_rate():
    result = calculate_real_interest_rate(nominal_rate=100, inflation_rate=5.5)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '89.5735'

def test_calculate_real_interest_rate_06_negative_nominal_rate():
    result = calculate_real_interest_rate(nominal_rate=-1, inflation_rate=5.5)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '-6.1611'

def test_calculate_real_interest_rate_07_lower_boundary_nominal_rate():
    result = calculate_real_interest_rate(nominal_rate=4.5, inflation_rate=5.5)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '-0.9479'

def test_calculate_real_interest_rate_08_upper_boundary_nominal_rate():
    result = calculate_real_interest_rate(nominal_rate=6.5, inflation_rate=5.5)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.9479'

def test_calculate_real_interest_rate_09_zero_inflation_rate():
    result = calculate_real_interest_rate(nominal_rate=5.5, inflation_rate=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '5.5'

def test_calculate_real_interest_rate_10_one_inflation_rate():
    result = calculate_real_interest_rate(nominal_rate=5.5, inflation_rate=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '4.4554'
