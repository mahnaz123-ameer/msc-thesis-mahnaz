import pytest

from cards import calculate_minimum_payment


def test_percentage_above_minimum_amount():
    # 5% of 20000 = 1000
    assert calculate_minimum_payment(20000) == pytest.approx(1000)


def test_minimum_amount_applies():
    # 5% of 5000 = 250 < 500
    assert calculate_minimum_payment(5000) == 500


def test_exactly_at_minimum_amount():
    # 5% of 10000 = 500
    assert calculate_minimum_payment(10000) == pytest.approx(500)


def test_just_above_minimum_amount():
    assert calculate_minimum_payment(10020) == pytest.approx(501)


def test_outstanding_smaller_than_min_amount_still_returns_min_amount():
    # Function does not cap at the outstanding balance
    assert calculate_minimum_payment(100) == 500


def test_custom_min_percent():
    assert calculate_minimum_payment(20000, min_percent=10) == pytest.approx(2000)


def test_custom_min_amount():
    assert calculate_minimum_payment(1000, min_amount=10) == pytest.approx(50)


def test_zero_min_percent_returns_min_amount():
    assert calculate_minimum_payment(1_000_000, min_percent=0) == 500


def test_float_outstanding():
    assert calculate_minimum_payment(12345.6) == pytest.approx(617.28)


def test_large_outstanding():
    assert calculate_minimum_payment(1e9) == pytest.approx(5e7)


def test_zero_outstanding_returns_zero():
    assert calculate_minimum_payment(0) == 0


def test_negative_outstanding_returns_zero():
    assert calculate_minimum_payment(-100) == 0


def test_none_outstanding_raises_type_error():
    with pytest.raises(TypeError):
        calculate_minimum_payment(None)


def test_string_outstanding_raises_type_error():
    with pytest.raises(TypeError):
        calculate_minimum_payment("1000")
