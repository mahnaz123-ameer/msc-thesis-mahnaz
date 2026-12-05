import pytest
from interest import calculate_tax_on_interest

def test_calculate_tax_normal_cases():
    # 10% tax on 100 is 10.0
    assert calculate_tax_on_interest(100, 10) == 10.0
    # 5% tax on 200 is 10.0
    assert calculate_tax_on_interest(200, 5) == 10.0
    # Default 10% tax on 150 is 15.0
    assert calculate_tax_on_interest(150) == 15.0

def test_calculate_tax_rounding():
    # 10% on 33.33 = 3.333 -> rounds to 3.33
    assert calculate_tax_on_interest(33.33, 10) == 3.33
    # 15% on 45.50 = 6.825 -> rounds to 6.83 (Python's round rounds half to even, 6.825 -> 6.82 or 6.83 depending on float representation, let's test a clear one)
    assert calculate_tax_on_interest(123.45, 7.5) == 9.26

def test_calculate_tax_zero_values():
    assert calculate_tax_on_interest(0, 10) == 0.0
    assert calculate_tax_on_interest(100, 0) == 0.0
    assert calculate_tax_on_interest(0, 0) == 0.0

def test_calculate_tax_invalid_inputs():
    # Negative interest earned
    assert calculate_tax_on_interest(-50, 10) is None
    # Negative tax rate
    assert calculate_tax_on_interest(100, -5) is None
    # Both negative
    assert calculate_tax_on_interest(-100, -10) is None
