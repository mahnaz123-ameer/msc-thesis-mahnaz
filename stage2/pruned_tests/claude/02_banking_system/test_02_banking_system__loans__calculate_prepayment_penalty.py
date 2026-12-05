import pytest

from loans import calculate_prepayment_penalty


def test_default_two_percent():
    assert calculate_prepayment_penalty(100000) == 2000.0


def test_custom_penalty_percent():
    assert calculate_prepayment_penalty(100000, penalty_percent=5) == 5000.0


def test_zero_penalty_percent():
    assert calculate_prepayment_penalty(100000, penalty_percent=0) == 0.0


def test_fractional_penalty_percent():
    assert calculate_prepayment_penalty(10000, penalty_percent=1.5) == 150.0


def test_rounding_to_two_decimals():
    assert calculate_prepayment_penalty(333.33) == 6.67


def test_small_outstanding():
    assert calculate_prepayment_penalty(0.01) == 0.0


def test_large_outstanding():
    assert calculate_prepayment_penalty(10_000_000) == 200000.0


def test_zero_outstanding_returns_none():
    assert calculate_prepayment_penalty(0) is None


def test_negative_outstanding_returns_none():
    assert calculate_prepayment_penalty(-500) is None


def test_none_outstanding_raises_type_error():
    with pytest.raises(TypeError):
        calculate_prepayment_penalty(None)


def test_string_outstanding_raises_type_error():
    with pytest.raises(TypeError):
        calculate_prepayment_penalty("1000")
