import pytest
from rating import calculate_effective_rating


def test_no_penalty():
    assert calculate_effective_rating(4.5, 0) == 4.5


def test_penalty_deducts_point_one_each():
    assert calculate_effective_rating(4.5, 5) == 4.0


def test_rounding():
    assert calculate_effective_rating(4.8, 3) == 4.5


def test_floor_at_one():
    assert calculate_effective_rating(2.0, 50) == 1.0


def test_min_rating_boundary():
    assert calculate_effective_rating(1, 0) == 1.0


def test_max_rating_boundary():
    assert calculate_effective_rating(5, 0) == 5.0


def test_below_range_returns_none():
    assert calculate_effective_rating(0.99, 0) is None


def test_above_range_returns_none():
    assert calculate_effective_rating(5.01, 0) is None


def test_zero_rating_none():
    assert calculate_effective_rating(0, 1) is None


def test_negative_penalty_increases_rating():
    assert calculate_effective_rating(4.0, -5) == 4.5


def test_returns_float():
    assert isinstance(calculate_effective_rating(3, 1), float)


def test_none_rating_raises():
    with pytest.raises(TypeError):
        calculate_effective_rating(None, 1)


def test_none_penalty_raises():
    with pytest.raises(TypeError):
        calculate_effective_rating(4, None)
