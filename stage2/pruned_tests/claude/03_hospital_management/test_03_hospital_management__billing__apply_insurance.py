import pytest
from billing import apply_insurance


def test_eighty_percent_coverage():
    assert apply_insurance(1000, 80) == 200.0


def test_zero_coverage_patient_pays_all():
    assert apply_insurance(1000, 0) == 1000.0


def test_full_coverage_patient_pays_nothing():
    assert apply_insurance(1000, 100) == 0.0


def test_max_coverage_caps_covered_amount():
    assert apply_insurance(10000, 80, max_coverage=5000) == 5000.0


def test_max_coverage_higher_than_covered_has_no_effect():
    assert apply_insurance(1000, 50, max_coverage=5000) == 500.0


def test_max_coverage_zero_means_no_coverage():
    assert apply_insurance(1000, 80, max_coverage=0) == 1000.0


def test_max_coverage_none_is_unlimited():
    assert apply_insurance(1000, 90, max_coverage=None) == 100.0


def test_rounding_to_two_decimals():
    assert apply_insurance(100, 33.333) == 66.67


def test_zero_bill():
    assert apply_insurance(0, 50) == 0.0


def test_negative_bill_returns_none():
    assert apply_insurance(-1, 50) is None


def test_negative_coverage_returns_none():
    assert apply_insurance(1000, -5) is None


def test_coverage_above_100_returns_none():
    assert apply_insurance(1000, 101) is None


def test_string_bill_raises_type_error():
    with pytest.raises(TypeError):
        apply_insurance("1000", 50)
