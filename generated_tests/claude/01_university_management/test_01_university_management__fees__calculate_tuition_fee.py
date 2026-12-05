import pytest
from fees import calculate_tuition_fee


def test_default_fee_per_credit():
    assert calculate_tuition_fee(15) == 75000


def test_single_credit():
    assert calculate_tuition_fee(1) == 5000


def test_zero_credits():
    assert calculate_tuition_fee(0) == 0


def test_custom_fee_per_credit():
    assert calculate_tuition_fee(12, fee_per_credit=3000) == 36000


def test_zero_fee_per_credit():
    assert calculate_tuition_fee(18, fee_per_credit=0) == 0


def test_fractional_credit_hours():
    assert calculate_tuition_fee(1.5) == pytest.approx(7500)


def test_large_credit_hours():
    assert calculate_tuition_fee(200) == 1_000_000


def test_negative_credit_hours_returns_none():
    assert calculate_tuition_fee(-1) is None


def test_small_negative_credit_hours_returns_none():
    assert calculate_tuition_fee(-0.5) is None


def test_none_credit_hours_raises():
    with pytest.raises(TypeError):
        calculate_tuition_fee(None)


def test_string_credit_hours_raises():
    with pytest.raises(TypeError):
        calculate_tuition_fee("12")
