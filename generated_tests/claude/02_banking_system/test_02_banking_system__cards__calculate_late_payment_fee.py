import pytest

from cards import calculate_late_payment_fee


def test_percentage_fee_above_minimum():
    # 2% of 50000 = 1000
    assert calculate_late_payment_fee(50000) == pytest.approx(1000)


def test_minimum_fee_for_small_outstanding():
    # 2% of 1000 = 20 < 300
    assert calculate_late_payment_fee(1000) == 300


def test_fee_exactly_at_minimum():
    # 2% of 15000 = 300
    assert calculate_late_payment_fee(15000) == pytest.approx(300)


def test_just_above_minimum():
    assert calculate_late_payment_fee(15050) == pytest.approx(301)


def test_tiny_outstanding_gets_minimum():
    assert calculate_late_payment_fee(0.01) == 300


def test_custom_fee_percent():
    assert calculate_late_payment_fee(20000, fee_percent=5) == pytest.approx(1000)


def test_custom_min_fee():
    assert calculate_late_payment_fee(1000, min_fee=5) == pytest.approx(20)


def test_zero_fee_percent_returns_min_fee():
    assert calculate_late_payment_fee(1_000_000, fee_percent=0) == 300


def test_float_outstanding():
    assert calculate_late_payment_fee(20000.5) == pytest.approx(400.01)


def test_zero_outstanding_returns_zero():
    assert calculate_late_payment_fee(0) == 0


def test_negative_outstanding_returns_zero():
    assert calculate_late_payment_fee(-1000) == 0


def test_zero_outstanding_ignores_custom_min_fee():
    assert calculate_late_payment_fee(0, min_fee=1000) == 0


def test_none_outstanding_raises_type_error():
    with pytest.raises(TypeError):
        calculate_late_payment_fee(None)


def test_string_outstanding_raises_type_error():
    with pytest.raises(TypeError):
        calculate_late_payment_fee("5000")
