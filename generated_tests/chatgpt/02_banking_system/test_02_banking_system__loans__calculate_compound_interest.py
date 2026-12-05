from loans import calculate_compound_interest
import json
import pytest


def test_calculate_compound_interest_01_normal_example():
    result = calculate_compound_interest(principal=10000, rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2203.91'

def test_calculate_compound_interest_02_zero_principal():
    result = calculate_compound_interest(principal=0, rate_percent=10, years=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_compound_interest_03_one_principal():
    result = calculate_compound_interest(principal=1, rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.22'

def test_calculate_compound_interest_04_principal():
    result = calculate_compound_interest(principal=10, rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2.2'

def test_calculate_compound_interest_05_principal():
    result = calculate_compound_interest(principal=100, rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '22.04'

def test_calculate_compound_interest_06_negative_principal():
    result = calculate_compound_interest(principal=-1, rate_percent=10, years=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_compound_interest_07_lower_boundary_principal():
    result = calculate_compound_interest(principal=9999, rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2203.69'

def test_calculate_compound_interest_08_upper_boundary_principal():
    result = calculate_compound_interest(principal=10001, rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '2204.13'

def test_calculate_compound_interest_09_zero_rate_percent():
    result = calculate_compound_interest(principal=10000, rate_percent=0, years=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_compound_interest_10_one_rate_percent():
    result = calculate_compound_interest(principal=10000, rate_percent=1, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '201.93'
