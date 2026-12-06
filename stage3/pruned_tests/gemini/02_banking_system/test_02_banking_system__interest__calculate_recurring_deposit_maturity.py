from interest import calculate_recurring_deposit_maturity
import pytest


def test_normal_case():
    # Example: 1000 per month, 6% annual rate, 12 months
    # monthly_rate = 0.06 / 12 = 0.005
    # maturity = 1000 * (((1.005**12 - 1) / 0.005) * 1.005)
    result = calculate_recurring_deposit_maturity(1000, 6.0, 12)
    assert result is not None
    assert isinstance(result, float)
    # Expected value is approximately 12335.56
    assert result == 12335.56


def test_short_duration():
    # 1 month recurring deposit
    # monthly_rate = 0.12 / 12 / 12 ... wait, 12% annual -> 1% monthly
    # maturity = 500 * (((1.01**1 - 1) / 0.01) * 1.01) = 500 * (1 * 1.01) = 505.0
    result = calculate_recurring_deposit_maturity(500, 12.0, 1)
    assert result == 505.0


def test_zero_monthly_deposit():
    result = calculate_recurring_deposit_maturity(0, 5.0, 12)
    assert result is None


def test_negative_monthly_deposit():
    result = calculate_recurring_deposit_maturity(-100, 5.0, 12)
    assert result is None


def test_zero_annual_rate():
    result = calculate_recurring_deposit_maturity(1000, 0, 12)
    assert result is None


def test_negative_annual_rate():
    result = calculate_recurring_deposit_maturity(1000, -4.5, 12)
    assert result is None


def test_zero_months():
    result = calculate_recurring_deposit_maturity(1000, 5.0, 0)
    assert result is None


def test_negative_months():
    result = calculate_recurring_deposit_maturity(1000, 5.0, -6)
    assert result is None


def test_floating_point_inputs():
    result = calculate_recurring_deposit_maturity(1250.50, 7.5, 24)
    assert result is not None
    assert isinstance(result, float)
    # Check that it rounds to 2 decimal places properly
    assert result == round(result, 2)
