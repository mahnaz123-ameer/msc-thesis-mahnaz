import pytest
from interest import calculate_real_interest_rate

def test_calculate_real_interest_rate_normal():
    # Nominal rate 5%, inflation rate 2%
    # ((1 + 0.05) / (1 + 0.02) - 1) * 100 = 2.941176... -> rounded to 2.9412
    result = calculate_real_interest_rate(5.0, 2.0)
    assert result == 2.9412

def test_calculate_real_interest_rate_zero_inflation():
    # Nominal rate 5%, inflation rate 0%
    result = calculate_real_interest_rate(5.0, 0.0)
    assert result == 5.0

def test_calculate_real_interest_rate_zero_nominal():
    # Nominal rate 0%, inflation rate 3%
    # ((1 + 0) / (1 + 0.03) - 1) * 100 = -2.91262... -> rounded to -2.9126
    result = calculate_real_interest_rate(0.0, 3.0)
    assert result == -2.9126

def test_calculate_real_interest_rate_high_inflation():
    # Hyperinflation scenario: nominal 10%, inflation 50%
    # ((1 + 0.10) / (1 + 0.50) - 1) * 100 = (1.1 / 1.5 - 1) * 100 = -26.66666... -> -26.6667
    result = calculate_real_interest_rate(10.0, 50.0)
    assert result == -26.6667

def test_calculate_real_interest_rate_negative_rates():
    # Negative nominal and negative inflation
    result = calculate_real_interest_rate(-2.0, -5.0)
    # ((1 - 0.02) / (1 - 0.05) - 1) * 100 = (0.98 / 0.95 - 1) * 100 = 3.15789... -> 3.1579
    assert result == 3.1579

def test_calculate_real_interest_rate_none_nominal():
    result = calculate_real_interest_rate(None, 2.0)
    assert result is None

def test_calculate_real_interest_rate_none_inflation():
    result = calculate_real_interest_rate(5.0, None)
    assert result is None

def test_calculate_real_interest_rate_both_none():
    result = calculate_real_interest_rate(None, None)
    assert result is None

def test_calculate_real_interest_rate_division_by_zero():
    # Inflation rate of -100% leads to division by zero: (1 + (-100 / 100)) = 0
    with pytest.raises(ZeroDivisionError):
        calculate_real_interest_rate(5.0, -100.0)
