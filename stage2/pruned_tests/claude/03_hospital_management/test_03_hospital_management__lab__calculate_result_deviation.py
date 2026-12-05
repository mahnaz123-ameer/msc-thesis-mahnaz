import pytest
from lab import calculate_result_deviation


def test_value_within_range():
    assert calculate_result_deviation(5, (1, 10)) == 0


def test_value_at_min_boundary():
    assert calculate_result_deviation(1, (1, 10)) == 0


def test_value_at_max_boundary():
    assert calculate_result_deviation(10, (1, 10)) == 0


def test_value_below_range():
    assert calculate_result_deviation(0.5, (1, 10)) == 0.5


def test_value_above_range():
    assert calculate_result_deviation(12, (1, 10)) == 2


def test_rounding_below():
    assert calculate_result_deviation(3.333, (4.5, 10)) == 1.17


def test_rounding_above():
    assert calculate_result_deviation(10.456, (1, 10)) == 0.46


def test_list_reference_range():
    assert calculate_result_deviation(15, [1, 10]) == 5


def test_negative_range():
    assert calculate_result_deviation(-20, (-10, -5)) == 10


def test_none_range_returns_none():
    assert calculate_result_deviation(5, None) is None


def test_empty_range_returns_none():
    assert calculate_result_deviation(5, ()) is None


def test_single_element_range_returns_none():
    assert calculate_result_deviation(5, (1,)) is None


def test_three_element_range_returns_none():
    assert calculate_result_deviation(5, (1, 5, 10)) is None


def test_non_numeric_value_raises():
    with pytest.raises(TypeError):
        calculate_result_deviation("high", (1, 10))
