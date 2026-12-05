import pytest
from staff import calculate_performance_score


def test_average_of_valid_ratings():
    assert calculate_performance_score([8, 9, 10]) == 9.0


def test_single_rating():
    assert calculate_performance_score([7]) == 7.0


def test_rounded_to_two_decimals():
    assert calculate_performance_score([7, 8, 8]) == 7.67


def test_boundaries_included():
    assert calculate_performance_score([1, 10]) == 5.5


def test_invalid_ratings_ignored():
    assert calculate_performance_score([0, 5, 11, 7]) == 6.0


def test_negative_ratings_ignored():
    assert calculate_performance_score([-3, 4]) == 4.0


def test_empty_list_returns_zero():
    assert calculate_performance_score([]) == 0.0


def test_none_returns_zero():
    assert calculate_performance_score(None) == 0.0


def test_all_invalid_returns_none():
    assert calculate_performance_score([0, 11, -1, 100]) is None


def test_float_ratings():
    assert calculate_performance_score([7.5, 8.5]) == 8.0


def test_tuple_input():
    assert calculate_performance_score((2, 4, 6)) == 4.0


def test_string_rating_raises():
    with pytest.raises(TypeError):
        calculate_performance_score(["5", 6])


def test_none_rating_in_list_raises():
    with pytest.raises(TypeError):
        calculate_performance_score([None, 5])
