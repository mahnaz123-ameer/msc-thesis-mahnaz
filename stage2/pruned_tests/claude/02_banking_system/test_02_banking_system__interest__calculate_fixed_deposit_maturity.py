import pytest
from interest import calculate_fixed_deposit_maturity


def test_default_quarterly():
    assert calculate_fixed_deposit_maturity(10000, 10, 1) == pytest.approx(11038.13, abs=0.01)


def test_yearly():
    assert calculate_fixed_deposit_maturity(10000, 10, 1, "yearly") == pytest.approx(11000.0)


def test_half_yearly():
    assert calculate_fixed_deposit_maturity(10000, 10, 1, "half_yearly") == pytest.approx(11025.0)


def test_monthly():
    assert calculate_fixed_deposit_maturity(10000, 10, 1, "monthly") == pytest.approx(11047.13, abs=0.01)


def test_multiple_years_yearly():
    assert calculate_fixed_deposit_maturity(10000, 10, 2, "yearly") == pytest.approx(12100.0)


def test_unknown_compounding_defaults_to_quarterly():
    assert calculate_fixed_deposit_maturity(10000, 10, 1, "daily") == \
        calculate_fixed_deposit_maturity(10000, 10, 1, "quarterly")


def test_more_frequent_compounding_yields_more():
    yearly = calculate_fixed_deposit_maturity(50000, 7, 3, "yearly")
    monthly = calculate_fixed_deposit_maturity(50000, 7, 3, "monthly")
    assert monthly > yearly


def test_fractional_years():
    assert calculate_fixed_deposit_maturity(10000, 10, 0.5, "half_yearly") == pytest.approx(10500.0)


def test_maturity_greater_than_principal():
    assert calculate_fixed_deposit_maturity(1000, 0.1, 1) > 1000


def test_zero_principal_returns_none():
    assert calculate_fixed_deposit_maturity(0, 10, 1) is None


def test_negative_principal_returns_none():
    assert calculate_fixed_deposit_maturity(-100, 10, 1) is None


def test_zero_rate_returns_none():
    assert calculate_fixed_deposit_maturity(1000, 0, 1) is None


def test_negative_rate_returns_none():
    assert calculate_fixed_deposit_maturity(1000, -5, 1) is None


def test_zero_years_returns_none():
    assert calculate_fixed_deposit_maturity(1000, 5, 0) is None


def test_negative_years_returns_none():
    assert calculate_fixed_deposit_maturity(1000, 5, -1) is None


def test_none_principal_raises():
    with pytest.raises(TypeError):
        calculate_fixed_deposit_maturity(None, 5, 1)
