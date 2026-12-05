import pytest
from billing import calculate_outstanding_payment


def test_partial_advance():
    assert calculate_outstanding_payment(1000, 300) == 700


def test_no_advance():
    assert calculate_outstanding_payment(1000, 0) == 1000


def test_fully_paid_returns_zero():
    assert calculate_outstanding_payment(1000, 1000) == 0


def test_overpaid_returns_zero():
    assert calculate_outstanding_payment(1000, 1500) == 0


def test_float_values_rounded():
    assert calculate_outstanding_payment(100.75, 50.5) == 50.25


def test_both_zero():
    assert calculate_outstanding_payment(0, 0) == 0


def test_negative_bill_returns_none():
    assert calculate_outstanding_payment(-100, 0) is None


def test_negative_advance_returns_none():
    assert calculate_outstanding_payment(100, -50) is None


def test_both_negative_returns_none():
    assert calculate_outstanding_payment(-1, -1) is None


def test_result_never_negative():
    assert calculate_outstanding_payment(10, 10000) >= 0


def test_string_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_outstanding_payment("1000", 100)


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        calculate_outstanding_payment(1000, None)
