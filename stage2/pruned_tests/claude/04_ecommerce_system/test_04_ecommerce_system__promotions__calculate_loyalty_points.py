import pytest
from promotions import calculate_loyalty_points


def test_points_basic():
    assert calculate_loyalty_points(250) == 2


def test_points_exact_hundred():
    assert calculate_loyalty_points(100) == 1


def test_points_below_hundred():
    assert calculate_loyalty_points(99) == 0


def test_points_float_total_truncated():
    assert calculate_loyalty_points(199.99) == 1


def test_points_custom_rate():
    assert calculate_loyalty_points(1000, 5) == 50


def test_points_custom_rate_keyword():
    assert calculate_loyalty_points(350, points_per_100=2) == 6


def test_points_zero_rate():
    assert calculate_loyalty_points(1000, 0) == 0


def test_points_zero_total():
    assert calculate_loyalty_points(0) == 0


def test_points_negative_total():
    assert calculate_loyalty_points(-500) == 0


def test_points_return_type_int():
    assert isinstance(calculate_loyalty_points(500), int)


def test_points_large_total():
    assert calculate_loyalty_points(1_000_000) == 10_000


def test_points_none_total_raises():
    with pytest.raises(TypeError):
        calculate_loyalty_points(None)


def test_points_string_total_raises():
    with pytest.raises(TypeError):
        calculate_loyalty_points("500")
