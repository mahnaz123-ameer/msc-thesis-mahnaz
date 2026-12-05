import pytest
from billing import apply_insurance


def test_normal_case_no_max_coverage():
    # 1000 total bill, 20% coverage -> 800 patient pays
    result = apply_insurance(1000.0, 20.0)
    assert result == 800.0


def test_normal_case_with_max_coverage_not_reached():
    # 1000 total bill, 20% coverage (200), max coverage 500 -> 800 patient pays
    result = apply_insurance(1000.0, 20.0, max_coverage=500.0)
    assert result == 800.0


def test_normal_case_with_max_coverage_reached():
    # 1000 total bill, 50% coverage (500), max coverage 300 -> 700 patient pays
    result = apply_insurance(1000.0, 50.0, max_coverage=300.0)
    assert result == 700.0


def test_zero_total_bill():
    result = apply_insurance(0.0, 50.0)
    assert result == 0.0


def test_zero_insurance_coverage():
    result = apply_insurance(500.0, 0.0)
    assert result == 500.0


def test_full_insurance_coverage():
    result = apply_insurance(500.0, 100.0)
    assert result == 0.0


def test_negative_total_bill():
    result = apply_insurance(-100.0, 20.0)
    assert result is None


def test_negative_insurance_coverage():
    result = apply_insurance(100.0, -10.0)
    assert result is None


def test_excessive_insurance_coverage():
    result = apply_insurance(100.0, 101.0)
    assert result is None


def test_rounding_behavior():
    # 333.33 total bill, 33% coverage (109.9989), patient pays 223.3311 -> rounded to 223.33
    result = apply_insurance(333.33, 33.0)
    assert result == 223.33
