import pytest

from cards import calculate_cash_advance_fee


def test_percentage_fee_above_minimum():
    # 3% of 20000 = 600 > 250
    assert calculate_cash_advance_fee(20000) == pytest.approx(600)


def test_minimum_fee_applies_for_small_amount():
    # 3% of 1000 = 30 < 250
    assert calculate_cash_advance_fee(1000) == 250


def test_fee_exactly_equals_minimum():
    # 3% of 8333.33... ~ 250; use exact value: 3% of 25000/3
    assert calculate_cash_advance_fee(25000 / 3) == pytest.approx(250)


def test_just_above_minimum_threshold():
    # 3% of 10000 = 300
    assert calculate_cash_advance_fee(10000) == pytest.approx(300)


def test_very_small_positive_amount_gets_minimum():
    assert calculate_cash_advance_fee(0.01) == 250


def test_custom_fee_percent():
    assert calculate_cash_advance_fee(10000, fee_percent=5) == pytest.approx(500)


def test_custom_min_fee():
    assert calculate_cash_advance_fee(1000, min_fee=10) == pytest.approx(30)


def test_custom_fee_and_min_fee():
    assert calculate_cash_advance_fee(1000, fee_percent=10, min_fee=50) == pytest.approx(100)


def test_zero_fee_percent_returns_min_fee():
    assert calculate_cash_advance_fee(100000, fee_percent=0) == 250


def test_zero_min_fee_returns_percentage():
    assert calculate_cash_advance_fee(100, min_fee=0) == pytest.approx(3)


def test_float_amount():
    assert calculate_cash_advance_fee(12345.67) == pytest.approx(370.3701)


def test_large_amount():
    assert calculate_cash_advance_fee(10_000_000) == pytest.approx(300_000)


def test_zero_amount_returns_none():
    assert calculate_cash_advance_fee(0) is None


def test_negative_amount_returns_none():
    assert calculate_cash_advance_fee(-500) is None


def test_none_amount_raises_type_error():
    with pytest.raises(TypeError):
        calculate_cash_advance_fee(None)


def test_string_amount_raises_type_error():
    with pytest.raises(TypeError):
        calculate_cash_advance_fee("1000")
