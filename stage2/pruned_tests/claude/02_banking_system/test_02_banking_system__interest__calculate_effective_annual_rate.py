import pytest
from interest import calculate_effective_annual_rate


def test_annual_compounding_equals_nominal():
    assert calculate_effective_annual_rate(10, 1) == pytest.approx(10.0)


def test_monthly_compounding():
    assert calculate_effective_annual_rate(12, 12) == pytest.approx(12.6825, abs=1e-4)


def test_quarterly_compounding():
    assert calculate_effective_annual_rate(12, 4) == pytest.approx(12.5509, abs=1e-4)


def test_semi_annual_compounding():
    # (1.05)^2 - 1 = 10.25%
    assert calculate_effective_annual_rate(10, 2) == pytest.approx(10.25)


def test_ear_greater_than_nominal_when_compounding_more_than_once():
    assert calculate_effective_annual_rate(8, 365) > 8


def test_more_frequent_compounding_gives_higher_ear():
    assert calculate_effective_annual_rate(10, 12) > calculate_effective_annual_rate(10, 4)


def test_result_has_at_most_four_decimals():
    result = calculate_effective_annual_rate(7, 12)
    assert result == round(result, 4)


def test_small_rate():
    assert calculate_effective_annual_rate(0.01, 12) == pytest.approx(0.01, abs=1e-4)


def test_zero_rate_returns_none():
    assert calculate_effective_annual_rate(0, 12) is None


def test_negative_rate_returns_none():
    assert calculate_effective_annual_rate(-5, 12) is None


def test_zero_compounds_returns_none():
    assert calculate_effective_annual_rate(10, 0) is None


def test_negative_compounds_returns_none():
    assert calculate_effective_annual_rate(10, -4) is None


def test_none_rate_raises():
    with pytest.raises(TypeError):
        calculate_effective_annual_rate(None, 12)


def test_string_compounds_raises():
    with pytest.raises(TypeError):
        calculate_effective_annual_rate(10, "12")
