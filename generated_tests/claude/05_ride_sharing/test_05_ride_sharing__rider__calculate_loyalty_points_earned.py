import pytest
from rider import calculate_loyalty_points_earned


def test_points_for_round_fare():
    assert calculate_loyalty_points_earned(100) == 10


def test_points_truncate_not_round():
    assert calculate_loyalty_points_earned(99) == 9


def test_points_for_fare_below_ten():
    assert calculate_loyalty_points_earned(9.99) == 0


def test_points_for_exactly_ten():
    assert calculate_loyalty_points_earned(10) == 1


def test_points_for_float_fare():
    assert calculate_loyalty_points_earned(155.75) == 15


def test_points_for_large_fare():
    assert calculate_loyalty_points_earned(1_000_000) == 100_000


def test_points_returns_int():
    assert isinstance(calculate_loyalty_points_earned(123.4), int)


def test_points_small_positive_fare():
    assert calculate_loyalty_points_earned(0.01) == 0


def test_points_zero_fare():
    assert calculate_loyalty_points_earned(0) == 0


def test_points_negative_fare():
    assert calculate_loyalty_points_earned(-50) == 0


def test_points_none_fare_raises_type_error():
    with pytest.raises(TypeError):
        calculate_loyalty_points_earned(None)


def test_points_string_fare_raises_type_error():
    with pytest.raises(TypeError):
        calculate_loyalty_points_earned("100")
