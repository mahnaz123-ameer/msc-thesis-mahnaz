import pytest
from payment import validate_payment_amount


def test_exact_match():
    assert validate_payment_amount(100, 100) is True


def test_within_default_tolerance_above():
    assert validate_payment_amount(100, 100.005) is True


def test_within_default_tolerance_below():
    assert validate_payment_amount(100, 99.995) is True


def test_outside_default_tolerance_above():
    assert validate_payment_amount(100, 100.02) is False


def test_outside_default_tolerance_below():
    assert validate_payment_amount(100, 99.98) is False


def test_custom_tolerance_boundary_inclusive():
    assert validate_payment_amount(10, 11, tolerance=1) is True


def test_custom_tolerance_exceeded():
    assert validate_payment_amount(10, 12, tolerance=1) is False


def test_zero_tolerance_exact():
    assert validate_payment_amount(50, 50, 0) is True


def test_zero_tolerance_mismatch():
    assert validate_payment_amount(50, 50.001, 0) is False


def test_zero_amounts():
    assert validate_payment_amount(0, 0) is True


def test_negative_amounts():
    assert validate_payment_amount(-10, -10.005) is True


def test_large_difference():
    assert validate_payment_amount(1000, 0) is False


def test_string_amount_raises():
    with pytest.raises(TypeError):
        validate_payment_amount("100", 100)


def test_none_received_raises():
    with pytest.raises(TypeError):
        validate_payment_amount(100, None)
