from interest import calculate_savings_interest
import json
import pytest


def test_calculate_savings_interest_01_normal_example():
    result = calculate_savings_interest(balance=5000, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '500.0'

def test_calculate_savings_interest_02_zero_balance():
    result = calculate_savings_interest(balance=0, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_savings_interest_03_one_balance():
    result = calculate_savings_interest(balance=1, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.1'

def test_calculate_savings_interest_04_balance():
    result = calculate_savings_interest(balance=10, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_savings_interest_05_balance():
    result = calculate_savings_interest(balance=100, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.0'

def test_calculate_savings_interest_06_negative_balance():
    result = calculate_savings_interest(balance=-1, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_savings_interest_07_lower_boundary_balance():
    result = calculate_savings_interest(balance=4999, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '499.9'

def test_calculate_savings_interest_08_upper_boundary_balance():
    result = calculate_savings_interest(balance=5001, annual_rate_percent=10, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '500.1'

def test_calculate_savings_interest_09_zero_annual_rate_percent():
    result = calculate_savings_interest(balance=5000, annual_rate_percent=0, months=12)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_savings_interest_10_one_annual_rate_percent():
    result = calculate_savings_interest(balance=5000, annual_rate_percent=1, months=12)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '50.0'
