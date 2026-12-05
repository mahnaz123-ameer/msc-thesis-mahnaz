import pytest
from billing import calculate_bed_charge


@pytest.mark.parametrize("ward, rate", [
    ("general", 1000),
    ("semi_private", 2500),
    ("private", 5000),
    ("icu", 15000),
    ("nicu", 20000),
])
def test_daily_rates_for_each_ward(ward, rate):
    assert calculate_bed_charge(ward, 1) == rate


def test_multiple_days_general():
    assert calculate_bed_charge("general", 5) == 5000


def test_multiple_days_icu():
    assert calculate_bed_charge("icu", 3) == 45000


def test_zero_days_returns_zero():
    assert calculate_bed_charge("private", 0) == 0


def test_fractional_days():
    assert calculate_bed_charge("general", 1.5) == 1500


def test_negative_days_returns_none():
    assert calculate_bed_charge("general", -1) is None


def test_unknown_ward_returns_none():
    assert calculate_bed_charge("vip", 2) is None


def test_ward_type_case_sensitive():
    assert calculate_bed_charge("ICU", 2) is None


def test_empty_ward_type_returns_none():
    assert calculate_bed_charge("", 2) is None


def test_none_ward_type_returns_none():
    assert calculate_bed_charge(None, 2) is None


def test_negative_days_with_unknown_ward_returns_none():
    assert calculate_bed_charge("unknown", -3) is None


def test_string_days_raises_type_error():
    with pytest.raises(TypeError):
        calculate_bed_charge("general", "2")


def test_unhashable_ward_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_bed_charge(["general"], 2)
