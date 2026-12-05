from interest import calculate_recurring_deposit_maturity
import json
import pytest


def test_calculate_recurring_deposit_maturity_01_normal_example():
    result = calculate_recurring_deposit_maturity(monthly_deposit=1000, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12670.28'

def test_calculate_recurring_deposit_maturity_02_zero_monthly_deposit():
    result = calculate_recurring_deposit_maturity(monthly_deposit=0, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_recurring_deposit_maturity_03_one_monthly_deposit():
    result = calculate_recurring_deposit_maturity(monthly_deposit=1, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12.67'

def test_calculate_recurring_deposit_maturity_04_monthly_deposit():
    result = calculate_recurring_deposit_maturity(monthly_deposit=10, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '126.7'

def test_calculate_recurring_deposit_maturity_05_monthly_deposit():
    result = calculate_recurring_deposit_maturity(monthly_deposit=100, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1267.03'

def test_calculate_recurring_deposit_maturity_06_negative_monthly_deposit():
    result = calculate_recurring_deposit_maturity(monthly_deposit=-1, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_recurring_deposit_maturity_07_lower_boundary_monthly_deposit():
    result = calculate_recurring_deposit_maturity(monthly_deposit=999, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12657.61'

def test_calculate_recurring_deposit_maturity_08_upper_boundary_monthly_deposit():
    result = calculate_recurring_deposit_maturity(monthly_deposit=1001, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12682.95'

def test_calculate_recurring_deposit_maturity_09_zero_annual_rate_percent():
    result = calculate_recurring_deposit_maturity(monthly_deposit=1000, annual_rate_percent=0, months=12)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_recurring_deposit_maturity_10_one_annual_rate_percent():
    result = calculate_recurring_deposit_maturity(monthly_deposit=1000, annual_rate_percent=1, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '12065.2'
