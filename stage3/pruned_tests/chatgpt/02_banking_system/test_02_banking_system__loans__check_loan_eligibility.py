from loans import check_loan_eligibility
import json
import pytest


def test_check_loan_eligibility_01_normal_example():
    result = check_loan_eligibility(monthly_income=60000, existing_debt=1000, credit_score=720, age=25)
    assert type(result).__name__ == 'tuple'

def test_check_loan_eligibility_02_zero_monthly_income():
    result = check_loan_eligibility(monthly_income=0, existing_debt=1000, credit_score=720, age=25)
    assert type(result).__name__ == 'tuple'

def test_check_loan_eligibility_03_one_monthly_income():
    result = check_loan_eligibility(monthly_income=1, existing_debt=1000, credit_score=720, age=25)
    assert type(result).__name__ == 'tuple'



def test_check_loan_eligibility_06_negative_monthly_income():
    result = check_loan_eligibility(monthly_income=-1, existing_debt=1000, credit_score=720, age=25)
    assert type(result).__name__ == 'tuple'




