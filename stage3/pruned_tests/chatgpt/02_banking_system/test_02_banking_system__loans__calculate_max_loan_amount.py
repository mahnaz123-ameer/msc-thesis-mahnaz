from loans import calculate_max_loan_amount
import json
import pytest



def test_calculate_max_loan_amount_02_zero_monthly_income():
    result = calculate_max_loan_amount(monthly_income=0, credit_score=649)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'

def test_calculate_max_loan_amount_03_one_monthly_income():
    result = calculate_max_loan_amount(monthly_income=1, credit_score=649)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '8.0'



def test_calculate_max_loan_amount_06_negative_monthly_income():
    result = calculate_max_loan_amount(monthly_income=-1, credit_score=649)
    assert type(result).__name__ == 'NoneType'
    assert json.dumps(result, ensure_ascii=False, default=repr) == 'null'



def test_calculate_max_loan_amount_09_credit_score():
    result = calculate_max_loan_amount(monthly_income=60000, credit_score=720)
    assert type(result).__name__ == 'float'
    assert json.dumps(result, ensure_ascii=False, default=repr) == '660000.0'

