import pytest
from billing import calculate_surgery_fee


def test_minor_surgery_fee():
    assert calculate_surgery_fee("minor") == 15000


def test_moderate_surgery_fee():
    assert calculate_surgery_fee("moderate") == 50000


def test_major_surgery_fee():
    assert calculate_surgery_fee("major") == 150000


def test_emergency_surgery_fee():
    assert calculate_surgery_fee("emergency") == 200000


def test_cardiac_surgery_fee():
    assert calculate_surgery_fee("cardiac") == 500000


def test_fees_are_increasing_by_severity():
    fees = [calculate_surgery_fee(t) for t in ["minor", "moderate", "major", "emergency", "cardiac"]]
    assert fees == sorted(fees)


def test_unknown_surgery_type_returns_none():
    assert calculate_surgery_fee("cosmetic") is None


def test_empty_string_returns_none():
    assert calculate_surgery_fee("") is None


def test_surgery_type_is_case_sensitive():
    assert calculate_surgery_fee("Minor") is None
    assert calculate_surgery_fee("CARDIAC") is None


def test_surgery_type_with_whitespace_returns_none():
    assert calculate_surgery_fee(" major ") is None


def test_none_surgery_type_returns_none():
    assert calculate_surgery_fee(None) is None


def test_numeric_surgery_type_returns_none():
    assert calculate_surgery_fee(15000) is None


def test_unhashable_surgery_type_raises_type_error():
    with pytest.raises(TypeError):
        calculate_surgery_fee(["minor"])


def test_return_type_is_int_for_valid_type():
    assert isinstance(calculate_surgery_fee("minor"), int)
