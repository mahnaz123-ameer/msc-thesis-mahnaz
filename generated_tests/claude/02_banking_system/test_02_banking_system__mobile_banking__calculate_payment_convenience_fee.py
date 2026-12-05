import pytest

from mobile_banking import calculate_payment_convenience_fee


def test_default_one_percent():
    assert calculate_payment_convenience_fee(1000) == 10.0


def test_custom_percent():
    assert calculate_payment_convenience_fee(1000, percent=2.5) == 25.0


def test_zero_percent():
    assert calculate_payment_convenience_fee(1000, percent=0) == 0.0


def test_rounding_two_decimals():
    assert calculate_payment_convenience_fee(333.33) == 3.33


def test_small_amount_rounds_to_zero():
    assert calculate_payment_convenience_fee(0.1) == 0.0


def test_large_amount():
    assert calculate_payment_convenience_fee(10_000_000) == 100000.0


def test_negative_percent_gives_negative_fee():
    assert calculate_payment_convenience_fee(1000, percent=-1) == -10.0


def test_zero_amount_returns_none():
    assert calculate_payment_convenience_fee(0) is None


def test_negative_amount_returns_none():
    assert calculate_payment_convenience_fee(-50) is None


def test_none_amount_raises_type_error():
    with pytest.raises(TypeError):
        calculate_payment_convenience_fee(None)


def test_string_percent_raises_type_error():
    with pytest.raises(TypeError):
        calculate_payment_convenience_fee(1000, percent="1")
