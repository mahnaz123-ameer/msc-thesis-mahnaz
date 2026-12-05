from interest import calculate_tax_on_interest
import json
import pytest


def test_calculate_tax_on_interest_01_normal_example():
    result = calculate_tax_on_interest(interest_earned=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.0'

def test_calculate_tax_on_interest_02_zero_interest_earned():
    result = calculate_tax_on_interest(interest_earned=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_tax_on_interest_03_one_interest_earned():
    result = calculate_tax_on_interest(interest_earned=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.1'

def test_calculate_tax_on_interest_04_interest_earned():
    result = calculate_tax_on_interest(interest_earned=100)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.0'

def test_calculate_tax_on_interest_05_negative_interest_earned():
    result = calculate_tax_on_interest(interest_earned=-1)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_tax_on_interest_06_lower_boundary_interest_earned():
    result = calculate_tax_on_interest(interest_earned=9)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.9'

def test_calculate_tax_on_interest_07_upper_boundary_interest_earned():
    result = calculate_tax_on_interest(interest_earned=11)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '1.1'

def test_calculate_tax_on_interest_08_zero_tax_rate_percent():
    result = calculate_tax_on_interest(interest_earned=10, tax_rate_percent=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

def test_calculate_tax_on_interest_09_one_tax_rate_percent():
    result = calculate_tax_on_interest(interest_earned=10, tax_rate_percent=1)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.1'

def test_calculate_tax_on_interest_10_tax_rate_percent():
    result = calculate_tax_on_interest(interest_earned=10, tax_rate_percent=100)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '10.0'
