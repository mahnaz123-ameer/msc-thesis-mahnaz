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

def test_check_loan_eligibility_04_monthly_income():
    result = check_loan_eligibility(monthly_income=10, existing_debt=1000, credit_score=720, age=25)
    assert type(result).__name__ == 'tuple'

def test_check_loan_eligibility_05_monthly_income():
    result = check_loan_eligibility(monthly_income=100, existing_debt=1000, credit_score=720, age=25)
    assert type(result).__name__ == 'tuple'

def test_check_loan_eligibility_06_negative_monthly_income():
    result = check_loan_eligibility(monthly_income=-1, existing_debt=1000, credit_score=720, age=25)
    assert type(result).__name__ == 'tuple'

def test_check_loan_eligibility_07_lower_boundary_monthly_income():
    result = check_loan_eligibility(monthly_income=59999, existing_debt=1000, credit_score=720, age=25)
    assert type(result).__name__ == 'tuple'

def test_check_loan_eligibility_08_upper_boundary_monthly_income():
    result = check_loan_eligibility(monthly_income=60001, existing_debt=1000, credit_score=720, age=25)
    assert type(result).__name__ == 'tuple'

def test_check_loan_eligibility_09_zero_existing_debt():
    result = check_loan_eligibility(monthly_income=60000, existing_debt=0, credit_score=720, age=25)
    assert type(result).__name__ == 'tuple'

def test_check_loan_eligibility_10_one_existing_debt():
    result = check_loan_eligibility(monthly_income=60000, existing_debt=1, credit_score=720, age=25)
    assert type(result).__name__ == 'tuple'
