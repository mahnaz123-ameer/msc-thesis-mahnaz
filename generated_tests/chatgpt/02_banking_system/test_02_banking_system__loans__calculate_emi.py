from loans import calculate_emi
import json
import pytest


def test_calculate_emi_01_normal_example():
    result = calculate_emi(principal=10000, annual_rate_percent=10, tenure_months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '879.16'

def test_calculate_emi_02_zero_principal():
    result = calculate_emi(principal=0, annual_rate_percent=10, tenure_months=12)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_emi_03_one_principal():
    result = calculate_emi(principal=1, annual_rate_percent=10, tenure_months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.09'

def test_calculate_emi_04_principal():
    result = calculate_emi(principal=10, annual_rate_percent=10, tenure_months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.88'

def test_calculate_emi_05_principal():
    result = calculate_emi(principal=100, annual_rate_percent=10, tenure_months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '8.79'

def test_calculate_emi_06_negative_principal():
    result = calculate_emi(principal=-1, annual_rate_percent=10, tenure_months=12)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_emi_07_lower_boundary_principal():
    result = calculate_emi(principal=9999, annual_rate_percent=10, tenure_months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '879.07'

def test_calculate_emi_08_upper_boundary_principal():
    result = calculate_emi(principal=10001, annual_rate_percent=10, tenure_months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '879.25'

def test_calculate_emi_09_zero_annual_rate_percent():
    result = calculate_emi(principal=10000, annual_rate_percent=0, tenure_months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '833.33'

def test_calculate_emi_10_one_annual_rate_percent():
    result = calculate_emi(principal=10000, annual_rate_percent=1, tenure_months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '837.85'
