import pytest
from staff import calculate_provident_fund

def test_calculate_provident_fund_default_percentage():
    # Normal case with default 10% PF
    assert calculate_provident_fund(1000) == 100.0
    assert calculate_provident_fund(2500.50) == 250.05

def test_calculate_provident_fund_custom_percentage():
    # Normal case with custom PF percentage
    assert calculate_provident_fund(1000, pf_percent=12) == 120.0
    assert calculate_provident_fund(2000, pf_percent=5.5) == 110.0
    assert calculate_provident_fund(5000, pf_percent=0) == 0.0

def test_calculate_provident_fund_rounding():
    # Case requiring rounding to 2 decimal places
    assert calculate_provident_fund(3333, pf_percent=10) == 333.3
    assert calculate_provident_fund(1234.56, pf_percent=12.5) == 154.32

def test_calculate_provident_fund_zero_salary():
    # Edge case: basic_salary is zero
    assert calculate_provident_fund(0) is None

def test_calculate_provident_fund_negative_salary():
    # Edge case: basic_salary is negative
    assert calculate_provident_fund(-1000) is None
