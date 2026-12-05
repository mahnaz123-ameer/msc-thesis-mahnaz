import pytest
from interest import calculate_effective_annual_rate


def test_normal_case_monthly():
    # 5% nominal rate compounded monthly (12 times a year)
    # EAR = ((1 + 0.05 / 12) ** 12 - 1) * 100 ≈ 5.1162%
    result = calculate_effective_annual_rate(5.0, 12)
    assert result == 5.1162


def test_normal_case_annually():
    # 10% nominal rate compounded annually (1 time a year) should equal the nominal rate
    result = calculate_effective_annual_rate(10.0, 1)
    assert result == 10.0


def test_normal_case_daily():
    # 6% nominal rate compounded daily (365 times a year)
    result = calculate_effective_annual_rate(6.0, 365)
    assert result == 6.1836


def test_edge_case_small_rates():
    # Very small positive nominal rate and compounding frequency
    result = calculate_effective_annual_rate(0.01, 1)
    assert result == 0.01


def test_invalid_nominal_rate_zero():
    result = calculate_effective_annual_rate(0, 12)
    assert result is None


def test_invalid_nominal_rate_negative():
    result = calculate_effective_annual_rate(-5.0, 12)
    assert result is None


def test_invalid_compounds_per_year_zero():
    result = calculate_effective_annual_rate(5.0, 0)
    assert result is None


def test_invalid_compounds_per_year_negative():
    result = calculate_effective_annual_rate(5.0, -4)
    assert result is None


def test_both_invalid_inputs():
    result = calculate_effective_annual_rate(-5.0, 0)
    assert result is None
