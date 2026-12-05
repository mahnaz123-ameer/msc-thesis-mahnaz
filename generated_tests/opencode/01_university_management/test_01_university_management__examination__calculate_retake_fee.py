import pytest

from examination import calculate_retake_fee


def test_calculate_retake_fee_first_retake():
    assert calculate_retake_fee(100, 1) == 100


def test_calculate_retake_fee_multiple_retakes():
    assert calculate_retake_fee(100, 3) == 300


def test_calculate_retake_fee_zero_original_fee():
    assert calculate_retake_fee(0, 2) == 0


def test_calculate_retake_fee_float_original_fee():
    assert calculate_retake_fee(50.5, 2) == pytest.approx(101.0)


def test_calculate_retake_fee_large_retake_number():
    assert calculate_retake_fee(75, 10) == 750


def test_calculate_retake_fee_negative_original_fee():
    # Function performs a simple multiplication; negative fees are computed as-is.
    assert calculate_retake_fee(-100, 2) == -200


def test_calculate_retake_fee_zero_retake_number_returns_none():
    assert calculate_retake_fee(100, 0) is None


def test_calculate_retake_fee_negative_retake_number_returns_none():
    assert calculate_retake_fee(100, -1) is None


def test_calculate_retake_fee_large_negative_retake_number_returns_none():
    assert calculate_retake_fee(100, -10) is None


def test_calculate_retake_fee_non_numeric_original_fee_raises_type_error():
    with pytest.raises(TypeError):
        calculate_retake_fee(None, 2)


def test_calculate_retake_fee_non_numeric_retake_number_raises_type_error():
    with pytest.raises(TypeError):
        calculate_retake_fee(100, "2")
