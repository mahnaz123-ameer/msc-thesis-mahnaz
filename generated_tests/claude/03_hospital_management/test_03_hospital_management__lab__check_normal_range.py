import pytest
from lab import check_normal_range


def test_value_inside_range():
    assert check_normal_range(5, (1, 10)) is True


def test_value_at_lower_bound():
    assert check_normal_range(1, (1, 10)) is True


def test_value_at_upper_bound():
    assert check_normal_range(10, (1, 10)) is True


def test_value_below_range():
    assert check_normal_range(0.99, (1, 10)) is False


def test_value_above_range():
    assert check_normal_range(10.01, (1, 10)) is False


def test_float_range():
    assert check_normal_range(4.5, (3.5, 5.5)) is True


def test_list_range():
    assert check_normal_range(7, [5, 8]) is True


def test_negative_range():
    assert check_normal_range(-3, (-5, -1)) is True


def test_degenerate_range_equal_bounds():
    assert check_normal_range(5, (5, 5)) is True
    assert check_normal_range(6, (5, 5)) is False


def test_inverted_range_always_false():
    assert check_normal_range(5, (10, 1)) is False


def test_none_range_returns_none():
    assert check_normal_range(5, None) is None


def test_empty_range_returns_none():
    assert check_normal_range(5, ()) is None


def test_wrong_length_range_returns_none():
    assert check_normal_range(5, (1,)) is None
    assert check_normal_range(5, (1, 2, 3)) is None


def test_non_comparable_value_raises():
    with pytest.raises(TypeError):
        check_normal_range("5", (1, 10))
