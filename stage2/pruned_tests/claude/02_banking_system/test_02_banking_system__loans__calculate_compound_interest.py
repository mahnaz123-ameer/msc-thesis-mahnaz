import pytest
from loans import calculate_compound_interest


def test_annual_compounding_one_year():
    assert calculate_compound_interest(10000, 10, 1, compounds_per_year=1) == pytest.approx(1000.0)


def test_annual_compounding_two_years():
    assert calculate_compound_interest(10000, 10, 2, compounds_per_year=1) == pytest.approx(2100.0)


def test_default_monthly_compounding():
    assert calculate_compound_interest(10000, 10, 1) == pytest.approx(471.31, abs=0.01)


def test_quarterly_compounding():
    assert calculate_compound_interest(10000, 10, 1, compounds_per_year=4) == pytest.approx(381.29, abs=0.01)


def test_more_frequent_compounding_earns_more():
    assert calculate_compound_interest(5000, 8, 3, 12) > calculate_compound_interest(5000, 8, 3, 1)


def test_result_rounded_to_two_decimals():
    result = calculate_compound_interest(1234.56, 7.7, 3)
    assert result == round(result, 2)


def test_fractional_years():
    assert calculate_compound_interest(10000, 10, 0.5, compounds_per_year=2) == pytest.approx(500.0)


def test_zero_principal_returns_none():
    assert calculate_compound_interest(0, 10, 1) is None


def test_negative_principal_returns_none():
    assert calculate_compound_interest(-1, 10, 1) is None


def test_zero_rate_returns_none():
    assert calculate_compound_interest(1000, 0, 1) is None


def test_negative_rate_returns_none():
    assert calculate_compound_interest(1000, -5, 1) is None


def test_zero_years_returns_none():
    assert calculate_compound_interest(1000, 5, 0) is None


def test_negative_years_returns_none():
    assert calculate_compound_interest(1000, 5, -2) is None


def test_zero_compounds_per_year_raises():
    with pytest.raises(ZeroDivisionError):
        calculate_compound_interest(1000, 5, 1, compounds_per_year=0)


def test_none_principal_raises():
    with pytest.raises(TypeError):
        calculate_compound_interest(None, 5, 1)
