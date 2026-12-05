import pytest
from fare import calculate_waiting_charge


def test_waiting_charge_beyond_free_period():
    assert calculate_waiting_charge(10) == 35


def test_waiting_charge_one_minute_over():
    assert calculate_waiting_charge(4) == 5


def test_waiting_charge_within_free_period():
    assert calculate_waiting_charge(2) == 0


def test_waiting_charge_exactly_free_period():
    assert calculate_waiting_charge(3) == 0


def test_waiting_charge_zero_wait():
    assert calculate_waiting_charge(0) == 0


def test_waiting_charge_fractional_minutes():
    assert calculate_waiting_charge(3.5) == 2.5


def test_waiting_charge_rounding():
    assert calculate_waiting_charge(4.333, rate_per_min=3) == 4.0


def test_waiting_charge_custom_free_period():
    assert calculate_waiting_charge(10, free_wait_mins=5) == 25


def test_waiting_charge_custom_rate():
    assert calculate_waiting_charge(10, rate_per_min=2) == 14


def test_waiting_charge_no_free_period():
    assert calculate_waiting_charge(5, free_wait_mins=0) == 25


def test_waiting_charge_zero_rate():
    assert calculate_waiting_charge(10, rate_per_min=0) == 0


def test_waiting_charge_negative_wait_returns_zero():
    assert calculate_waiting_charge(-5) == 0


def test_waiting_charge_large_wait():
    assert calculate_waiting_charge(1003) == 5000


def test_waiting_charge_none_wait_raises_type_error():
    with pytest.raises(TypeError):
        calculate_waiting_charge(None)


def test_waiting_charge_string_wait_raises_type_error():
    with pytest.raises(TypeError):
        calculate_waiting_charge("10")
