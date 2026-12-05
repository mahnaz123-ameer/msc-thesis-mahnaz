import pytest
from fare import calculate_driver_commission


def test_default_commission():
    assert calculate_driver_commission(100) == 80.0


def test_custom_commission():
    assert calculate_driver_commission(100, 75) == 75.0


def test_rounding():
    assert calculate_driver_commission(10.555, 80) == 8.44


def test_hundred_percent():
    assert calculate_driver_commission(42.5, 100) == 42.5


def test_over_hundred_percent():
    assert calculate_driver_commission(10, 150) == 15.0


def test_small_fare():
    assert calculate_driver_commission(0.01) == 0.01


def test_zero_fare_returns_none():
    assert calculate_driver_commission(0) is None


def test_negative_fare_returns_none():
    assert calculate_driver_commission(-10) is None


def test_zero_commission_returns_none():
    assert calculate_driver_commission(100, 0) is None


def test_negative_commission_returns_none():
    assert calculate_driver_commission(100, -5) is None


def test_none_fare_raises():
    with pytest.raises(TypeError):
        calculate_driver_commission(None)


def test_string_fare_raises():
    with pytest.raises(TypeError):
        calculate_driver_commission("100")
