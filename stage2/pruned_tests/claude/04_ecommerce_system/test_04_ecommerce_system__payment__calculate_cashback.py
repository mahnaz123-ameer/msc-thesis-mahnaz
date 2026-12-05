import pytest
from payment import calculate_cashback


def test_basic_cashback():
    assert calculate_cashback(1000, 5) == 50


def test_cashback_capped_by_default_max():
    assert calculate_cashback(10000, 5) == 100


def test_cashback_exactly_at_cap():
    assert calculate_cashback(2000, 5) == 100


def test_custom_max_cashback():
    assert calculate_cashback(10000, 5, max_cashback=300) == 300
    assert calculate_cashback(1000, 10, max_cashback=500) == 100


def test_rounding():
    assert calculate_cashback(333.33, 3) == 10.0
    assert calculate_cashback(123.45, 2.5) == 3.09


def test_zero_amount():
    assert calculate_cashback(0, 5) == 0


def test_negative_amount():
    assert calculate_cashback(-100, 5) == 0


def test_zero_percent():
    assert calculate_cashback(1000, 0) == 0


def test_negative_percent():
    assert calculate_cashback(1000, -5) == 0


def test_max_cashback_zero():
    assert calculate_cashback(1000, 5, max_cashback=0) == 0


def test_hundred_percent_under_cap():
    assert calculate_cashback(50, 100) == 50


def test_non_numeric_amount_raises():
    with pytest.raises(TypeError):
        calculate_cashback("100", 5)


def test_none_percent_raises():
    with pytest.raises(TypeError):
        calculate_cashback(100, None)
