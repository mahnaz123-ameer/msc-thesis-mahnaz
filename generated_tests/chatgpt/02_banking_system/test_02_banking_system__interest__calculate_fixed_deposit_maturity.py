from interest import calculate_fixed_deposit_maturity
import json
import pytest


def test_calculate_fixed_deposit_maturity_01_normal_example():
    result = calculate_fixed_deposit_maturity(principal=10000, annual_rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12184.03'

def test_calculate_fixed_deposit_maturity_02_zero_principal():
    result = calculate_fixed_deposit_maturity(principal=0, annual_rate_percent=10, years=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_fixed_deposit_maturity_03_one_principal():
    result = calculate_fixed_deposit_maturity(principal=1, annual_rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.22'

def test_calculate_fixed_deposit_maturity_04_principal():
    result = calculate_fixed_deposit_maturity(principal=10, annual_rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12.18'

def test_calculate_fixed_deposit_maturity_05_principal():
    result = calculate_fixed_deposit_maturity(principal=100, annual_rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '121.84'

def test_calculate_fixed_deposit_maturity_06_negative_principal():
    result = calculate_fixed_deposit_maturity(principal=-1, annual_rate_percent=10, years=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_fixed_deposit_maturity_07_lower_boundary_principal():
    result = calculate_fixed_deposit_maturity(principal=9999, annual_rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12182.81'

def test_calculate_fixed_deposit_maturity_08_upper_boundary_principal():
    result = calculate_fixed_deposit_maturity(principal=10001, annual_rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12185.25'

def test_calculate_fixed_deposit_maturity_09_zero_annual_rate_percent():
    result = calculate_fixed_deposit_maturity(principal=10000, annual_rate_percent=0, years=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_fixed_deposit_maturity_10_one_annual_rate_percent():
    result = calculate_fixed_deposit_maturity(principal=10000, annual_rate_percent=1, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10201.76'
