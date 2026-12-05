import pytest
from lab import calculate_result_deviation


def test_within_range_returns_zero():
    assert calculate_result_deviation(75, (60, 100)) == 0


def test_below_min_returns_positive_deviation():
    assert calculate_result_deviation(50, (60, 100)) == 10


def test_above_max_returns_positive_deviation():
    assert calculate_result_deviation(115, (60, 100)) == 15


def test_float_rounding_below_and_above():
    assert calculate_result_deviation(9.1234, (10.0, 20.0)) == 0.88
    assert calculate_result_deviation(20.556, (10.0, 20.0)) == 0.56


def test_boundary_values_equal_min_and_max():
    assert calculate_result_deviation(60, (60, 100)) == 0
    assert calculate_result_deviation(100, (60, 100)) == 0


def test_zero_width_range():
    assert calculate_result_deviation(5, (5, 5)) == 0
    assert calculate_result_deviation(3, (5, 5)) == 2
    assert calculate_result_deviation(7, (5, 5)) == 2


def test_negative_values_and_list_range():
    assert calculate_result_deviation(-15, [-10, -2]) == 5
    assert calculate_result_deviation(0, [-10, -2]) == 2
    assert calculate_result_deviation(-5, [-10, -2]) == 0


def test_invalid_reference_range_returns_none():
    assert calculate_result_deviation(50, None) is None
    assert calculate_result_deviation(50, []) is None
    assert calculate_result_deviation(50, ()) is None
    assert calculate_result_deviation(50, (10,)) is None
    assert calculate_result_deviation(50, (10, 20, 30)) is None


def test_non_numeric_value_raises_type_error():
    with pytest.raises(TypeError):
        calculate_result_deviation(None, (10, 20))
    with pytest.raises(TypeError):
        calculate_result_deviation("15", (10, 20))
