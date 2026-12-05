from loans import calculate_max_loan_amount
import json
import pytest


def test_calculate_max_loan_amount_01_normal_example():
    result = calculate_max_loan_amount(monthly_income=60000, credit_score=649)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '480000.0'

def test_calculate_max_loan_amount_02_zero_monthly_income():
    result = calculate_max_loan_amount(monthly_income=0, credit_score=649)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_max_loan_amount_03_one_monthly_income():
    result = calculate_max_loan_amount(monthly_income=1, credit_score=649)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '8.0'

def test_calculate_max_loan_amount_04_monthly_income():
    result = calculate_max_loan_amount(monthly_income=10, credit_score=649)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '80.0'

def test_calculate_max_loan_amount_05_monthly_income():
    result = calculate_max_loan_amount(monthly_income=100, credit_score=649)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '800.0'

def test_calculate_max_loan_amount_06_negative_monthly_income():
    result = calculate_max_loan_amount(monthly_income=-1, credit_score=649)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_max_loan_amount_07_lower_boundary_monthly_income():
    result = calculate_max_loan_amount(monthly_income=59999, credit_score=649)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '479992.0'

def test_calculate_max_loan_amount_08_upper_boundary_monthly_income():
    result = calculate_max_loan_amount(monthly_income=60001, credit_score=649)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '480008.0'

def test_calculate_max_loan_amount_09_credit_score():
    result = calculate_max_loan_amount(monthly_income=60000, credit_score=720)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '660000.0'

def test_calculate_max_loan_amount_10_zero_credit_score():
    result = calculate_max_loan_amount(monthly_income=60000, credit_score=0)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '480000.0'
