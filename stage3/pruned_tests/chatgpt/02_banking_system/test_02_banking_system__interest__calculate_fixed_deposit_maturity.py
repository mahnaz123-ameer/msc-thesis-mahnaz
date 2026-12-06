from interest import calculate_fixed_deposit_maturity
import json
import pytest



def test_calculate_fixed_deposit_maturity_02_zero_principal():
    result = calculate_fixed_deposit_maturity(principal=0, annual_rate_percent=10, years=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_fixed_deposit_maturity_03_one_principal():
    result = calculate_fixed_deposit_maturity(principal=1, annual_rate_percent=10, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.22'



def test_calculate_fixed_deposit_maturity_06_negative_principal():
    result = calculate_fixed_deposit_maturity(principal=-1, annual_rate_percent=10, years=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_fixed_deposit_maturity_09_zero_annual_rate_percent():
    result = calculate_fixed_deposit_maturity(principal=10000, annual_rate_percent=0, years=2)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_fixed_deposit_maturity_10_one_annual_rate_percent():
    result = calculate_fixed_deposit_maturity(principal=10000, annual_rate_percent=1, years=2)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10201.76'
