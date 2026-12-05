import pytest
from billing import calculate_outstanding_payment


def test_partial_advance_payment():
    assert calculate_outstanding_payment(1000, 250) == 750


def test_full_advance_payment():
    assert calculate_outstanding_payment(500, 500) == 0


def test_overpayment_returns_zero():
    assert calculate_outstanding_payment(300, 500) == 0


def test_zero_bill_and_zero_advance():
    assert calculate_outstanding_payment(0, 0) == 0


def test_zero_advance_payment():
    assert calculate_outstanding_payment(450.5, 0) == 450.5


def test_float_rounding():
    assert calculate_outstanding_payment(1000.555, 200.123) == 800.43


def test_negative_total_bill_returns_none():
    assert calculate_outstanding_payment(-100, 50) is None


def test_negative_advance_paid_returns_none():
    assert calculate_outstanding_payment(100, -50) is None


def test_both_negative_returns_none():
    assert calculate_outstanding_payment(-10, -20) is None


def test_invalid_string_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_outstanding_payment("100", 50)
