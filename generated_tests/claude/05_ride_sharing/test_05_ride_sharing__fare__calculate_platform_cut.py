import pytest
from fare import calculate_platform_cut


def test_platform_cut_default_20_percent():
    assert calculate_platform_cut(100) == 20.0


def test_platform_cut_custom_percent():
    assert calculate_platform_cut(200, 15) == 30.0


def test_platform_cut_rounds_to_two_decimals():
    assert calculate_platform_cut(33.333) == 6.67


def test_platform_cut_fractional_percent():
    assert calculate_platform_cut(100, 12.5) == 12.5


def test_platform_cut_zero_percent():
    assert calculate_platform_cut(100, 0) == 0


def test_platform_cut_hundred_percent():
    assert calculate_platform_cut(150, 100) == 150


def test_platform_cut_small_fare():
    assert calculate_platform_cut(0.01) == 0.0


def test_platform_cut_large_fare():
    assert calculate_platform_cut(1_000_000) == 200000.0


def test_platform_cut_returns_float():
    assert isinstance(calculate_platform_cut(100), float)


def test_platform_cut_percent_above_100_not_capped():
    assert calculate_platform_cut(100, 150) == 150.0


def test_platform_cut_negative_percent_not_validated():
    assert calculate_platform_cut(100, -10) == -10.0


def test_platform_cut_zero_fare_returns_none():
    assert calculate_platform_cut(0) is None


def test_platform_cut_negative_fare_returns_none():
    assert calculate_platform_cut(-50, 10) is None


def test_platform_cut_none_fare_raises_type_error():
    with pytest.raises(TypeError):
        calculate_platform_cut(None)


def test_platform_cut_string_percent_raises_type_error():
    with pytest.raises(TypeError):
        calculate_platform_cut(100, "20")
