import pytest

from loans import calculate_outstanding_balance


def test_partial_payments():
    assert calculate_outstanding_balance(100000, [10000, 20000]) == 70000


def test_no_payments():
    assert calculate_outstanding_balance(50000, []) == 50000


def test_fully_paid():
    assert calculate_outstanding_balance(30000, [10000, 20000]) == 0


def test_overpaid_clamped_to_zero():
    assert calculate_outstanding_balance(30000, [50000]) == 0


def test_float_rounding():
    assert calculate_outstanding_balance(1000.555, [0.111]) == pytest.approx(1000.44)


def test_float_payments_precision():
    assert calculate_outstanding_balance(1.0, [0.1, 0.2]) == pytest.approx(0.7)


def test_payments_as_tuple():
    assert calculate_outstanding_balance(1000, (100, 200)) == 700


def test_payments_as_generator():
    assert calculate_outstanding_balance(1000, (x for x in [100, 100])) == 800


def test_negative_payment_increases_balance():
    assert calculate_outstanding_balance(1000, [-100]) == 1100


def test_many_small_payments():
    assert calculate_outstanding_balance(1000, [1] * 999) == 1


def test_zero_principal_returns_none():
    assert calculate_outstanding_balance(0, [100]) is None


def test_negative_principal_returns_none():
    assert calculate_outstanding_balance(-100, []) is None


def test_payments_none_raises_type_error():
    with pytest.raises(TypeError):
        calculate_outstanding_balance(1000, None)


def test_non_numeric_payment_raises_type_error():
    with pytest.raises(TypeError):
        calculate_outstanding_balance(1000, ["100"])


def test_principal_none_raises_type_error():
    with pytest.raises(TypeError):
        calculate_outstanding_balance(None, [100])
