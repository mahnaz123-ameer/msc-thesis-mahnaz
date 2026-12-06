import pytest
from interest import calculate_break_even_months

def test_normal_case():
    # Principal = 10000, monthly fee = 10, interest rate = 0.5% (monthly interest = 50)
    # monthly_interest (50) > monthly_fee (10)
    # months = 10 / (50 - 10) = 10 / 40 = 0.25 -> rounded to 0.3
    result = calculate_break_even_months(10000, 10, 0.5)
    assert result == 0.3

def test_normal_case_exact_rounding():
    # Principal = 1000, monthly fee = 5, interest rate = 2.0% (monthly interest = 20)
    # months = 5 / (20 - 5) = 5 / 15 = 0.3333... -> rounded to 0.3
    result = calculate_break_even_months(1000, 5, 2.0)
    assert result == 0.3

def test_zero_monthly_fee():
    # Zero monthly fee means break even is immediate (0 months)
    result = calculate_break_even_months(1000, 0, 1.0)
    assert result == 0.0

def test_principal_zero_or_negative():
    assert calculate_break_even_months(0, 10, 1.0) is None
    assert calculate_break_even_months(-1000, 10, 1.0) is None

def test_monthly_fee_negative():
    assert calculate_break_even_months(1000, -5, 1.0) is None

def test_monthly_interest_rate_zero_or_negative():
    assert calculate_break_even_months(1000, 10, 0) is None
    assert calculate_break_even_months(1000, 10, -1.5) is None

def test_monthly_interest_less_than_fee():
    # Monthly interest = 1000 * (0.5 / 100) = 5. Monthly fee = 10.
    # Interest does not cover fee, should return None.
    assert calculate_break_even_months(1000, 10, 0.5) is None

def test_monthly_interest_equal_to_fee():
    # Monthly interest = 1000 * (1.0 / 100) = 10. Monthly fee = 10.
    # Division by zero scenario, should return None.
    assert calculate_break_even_months(1000, 10, 1.0) is None
