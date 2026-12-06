import pytest
from loans import calculate_emi

def test_calculate_emi_normal_case():
    # Example: 100,000 principal, 5% annual rate, 12 months tenure
    # monthly_rate = 0.05 / 12 ≈ 0.00416667
    # Expected EMI calculation results in approx 8560.75
    result = calculate_emi(100000, 5.0, 12)
    assert result == 8560.75

def test_calculate_emi_zero_interest():
    # 12,000 principal, 0% annual rate, 12 months tenure -> 1000.0 per month
    result = calculate_emi(12000, 0, 12)
    assert result == 1000.0

def test_calculate_emi_zero_interest_rounding():
    # 10,000 principal, 0% annual rate, 3 months tenure -> 3333.3333... -> 3333.33
    result = calculate_emi(10000, 0.0, 3)
    assert result == 3333.33

def test_calculate_emi_zero_principal():
    result = calculate_emi(0, 5.0, 12)
    assert result is None

def test_calculate_emi_negative_principal():
    result = calculate_emi(-50000, 5.0, 12)
    assert result is None

def test_calculate_emi_zero_tenure():
    result = calculate_emi(100000, 5.0, 0)
    assert result is None

def test_calculate_emi_negative_tenure():
    result = calculate_emi(100000, 5.0, -12)
    assert result is None

def test_calculate_emi_float_tenure_or_values():
    # Testing with floating point principal and tenure if applicable, 
    # though tenure_months is typically integer, function handles math.
    result = calculate_emi(50000.50, 7.5, 24)
    assert isinstance(result, float)
    assert result > 0
