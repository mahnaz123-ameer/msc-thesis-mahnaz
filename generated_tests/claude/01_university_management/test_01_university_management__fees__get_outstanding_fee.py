import pytest
from fees import get_outstanding_fee


def test_partial_payment():
    assert get_outstanding_fee(10000, 4000) == 6000


def test_no_payment():
    assert get_outstanding_fee(10000, 0) == 10000


def test_full_payment():
    assert get_outstanding_fee(10000, 10000) == 0


def test_overpayment_returns_zero():
    assert get_outstanding_fee(10000, 15000) == 0


def test_zero_fee_zero_paid():
    assert get_outstanding_fee(0, 0) == 0


def test_float_rounding():
    assert get_outstanding_fee(100.10, 33.333) == pytest.approx(66.77)


def test_float_precision_handled():
    assert get_outstanding_fee(0.3, 0.1) == 0.2


def test_negative_total_returns_none():
    assert get_outstanding_fee(-1, 0) is None


def test_negative_paid_returns_none():
    assert get_outstanding_fee(100, -1) is None


def test_both_negative_returns_none():
    assert get_outstanding_fee(-100, -50) is None


def test_never_negative():
    assert get_outstanding_fee(1, 1000000) >= 0


def test_none_total_raises_type_error():
    with pytest.raises(TypeError):
        get_outstanding_fee(None, 0)


def test_string_paid_raises_type_error():
    with pytest.raises(TypeError):
        get_outstanding_fee(100, "50")
