import pytest
from interest import calculate_fixed_deposit_maturity


def test_normal_quarterly_compounding():
    # 1000 at 5% for 1 year, compounded quarterly
    # 1000 * (1 + 0.05/4)**4 = 1000 * (1.0125)**4 = 1050.945... -> 1050.95
    result = calculate_fixed_deposit_maturity(1000, 5.0, 1, "quarterly")
    assert result == 1050.95


def test_normal_monthly_compounding():
    result = calculate_fixed_deposit_maturity(10000, 6.0, 2, "monthly")
    # Expected calculation check
    expected = round(10000 * ((1 + 0.06 / 12) ** (12 * 2)), 2)
    assert result == expected


def test_normal_half_yearly_compounding():
    result = calculate_fixed_deposit_maturity(5000, 8.0, 3, "half_yearly")
    expected = round(5000 * ((1 + 0.08 / 2) ** (2 * 3)), 2)
    assert result == expected


def test_normal_yearly_compounding():
    result = calculate_fixed_deposit_maturity(2000, 10.0, 5, "yearly")
    expected = round(2000 * ((1 + 0.10 / 1) ** (1 * 5)), 2)
    assert result == expected


def test_default_compounding():
    # When compounding argument is omitted, it should default to "quarterly"
    result_default = calculate_fixed_deposit_maturity(1000, 5.0, 1)
    result_explicit = calculate_fixed_deposit_maturity(1000, 5.0, 1, "quarterly")
    assert result_default == result_explicit


def test_invalid_compounding_falls_back_to_quarterly():
    # Unknown compounding method defaults to quarterly (n=4)
    result_unknown = calculate_fixed_deposit_maturity(1000, 5.0, 1, "daily")
    result_quarterly = calculate_fixed_deposit_maturity(1000, 5.0, 1, "quarterly")
    assert result_unknown == result_quarterly


@pytest.mark.parametrize(
    "principal, annual_rate_percent, years",
    [
        (0, 5.0, 1),       # Zero principal
        (-1000, 5.0, 1),   # Negative principal
        (1000, 0, 1),      # Zero rate
        (1000, -5.0, 1),   # Negative rate
        (1000, 5.0, 0),    # Zero years
        (1000, 5.0, -1),   # Negative years
    ],
)
def test_invalid_inputs_return_none(principal, annual_rate_percent, years):
    result = calculate_fixed_deposit_maturity(principal, annual_rate_percent, years)
    assert result is None
