from interest import calculate_break_even_months
import json
import pytest


def test_calculate_break_even_months_01_normal_example():
    result = calculate_break_even_months(principal=10000, monthly_fee=50, monthly_interest_rate_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.1'



def test_calculate_break_even_months_04_principal():
    result = calculate_break_even_months(principal=10, monthly_fee=50, monthly_interest_rate_percent=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'


def test_calculate_break_even_months_06_negative_principal():
    result = calculate_break_even_months(principal=-1, monthly_fee=50, monthly_interest_rate_percent=10)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_break_even_months_09_zero_monthly_fee():
    result = calculate_break_even_months(principal=10000, monthly_fee=0, monthly_interest_rate_percent=10)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '0.0'

