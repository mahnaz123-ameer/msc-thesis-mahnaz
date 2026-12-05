import pytest
from safety import calculate_distance


def test_three_four_five():
    assert calculate_distance((0, 0), (3, 4)) == 5.0


def test_same_point_zero():
    assert calculate_distance((23.8, 90.4), (23.8, 90.4)) == 0.0


def test_symmetric():
    a, b = (1.5, 2.5), (-3.0, 7.25)
    assert calculate_distance(a, b) == calculate_distance(b, a)


def test_negative_coordinates():
    assert calculate_distance((-1, -1), (2, 3)) == 5.0


def test_rounded_to_four_decimals():
    assert calculate_distance((0, 0), (1, 1)) == 1.4142


def test_small_distance():
    assert calculate_distance((23.8103, 90.4125), (23.8104, 90.4125)) == 0.0001


def test_lists_accepted():
    assert calculate_distance([0, 0], [0, 2]) == 2.0


def test_none_point1_returns_none():
    assert calculate_distance(None, (1, 1)) is None


def test_none_point2_returns_none():
    assert calculate_distance((1, 1), None) is None


def test_empty_tuple_returns_none():
    assert calculate_distance((), (1, 1)) is None
    assert calculate_distance((1, 1), []) is None


def test_wrong_length_raises():
    with pytest.raises(ValueError):
        calculate_distance((1, 2, 3), (1, 1))


def test_single_value_point_raises():
    with pytest.raises(ValueError):
        calculate_distance((1,), (1, 1))


def test_non_numeric_raises():
    with pytest.raises(TypeError):
        calculate_distance(("a", "b"), (1, 1))
