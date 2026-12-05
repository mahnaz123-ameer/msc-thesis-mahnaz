import pytest
from fees import is_fee_cleared


def test_fully_paid():
    assert is_fee_cleared(50000, 50000) is True


def test_partially_paid():
    assert is_fee_cleared(50000, 30000) is False


def test_within_default_tolerance():
    assert is_fee_cleared(100.0, 99.995) is True


def test_outside_default_tolerance():
    assert is_fee_cleared(100.0, 99.9) is False


def test_one_unit_short_is_not_cleared():
    assert is_fee_cleared(1000, 999) is False


def test_custom_tolerance_allows_small_shortfall():
    assert is_fee_cleared(1000, 995, tolerance=10) is True


def test_custom_tolerance_exact_boundary():
    assert is_fee_cleared(1000, 990, tolerance=10) is True


def test_zero_tolerance_requires_full_payment():
    assert is_fee_cleared(1000, 1000, tolerance=0) is True
    assert is_fee_cleared(1000, 999.99, tolerance=0) is False


def test_zero_fee_zero_paid():
    assert is_fee_cleared(0, 0) is True


def test_returns_bool():
    assert isinstance(is_fee_cleared(100, 100), bool)
    assert isinstance(is_fee_cleared(100, 10), bool)


def test_none_amount_paid_raises_or_not_cleared():
    try:
        result = is_fee_cleared(100, None)
    except TypeError:
        return
    assert result is False


def test_string_total_fee_raises_or_not_cleared():
    try:
        result = is_fee_cleared("100", 100)
    except TypeError:
        return
    assert result is False
