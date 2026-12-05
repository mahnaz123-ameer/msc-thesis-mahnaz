from grades import calculate_class_average

import pytest


def test_calculate_class_average_normal_integers():
    assert calculate_class_average([80, 90, 100]) == 90.0


def test_calculate_class_average_rounding():
    assert calculate_class_average([1, 1, 2]) == 1.33


def test_calculate_class_average_single_value():
    assert calculate_class_average([75]) == 75.0


def test_calculate_class_average_floats():
    assert calculate_class_average([10.5, 20.5, 30.0]) == 20.33


def test_calculate_class_average_empty_list():
    assert calculate_class_average([]) == 0.0


def test_calculate_class_average_zeros():
    assert calculate_class_average([0, 0, 0]) == 0.0


def test_calculate_class_average_negative_numbers():
    assert calculate_class_average([-10, 0, 10]) == 0.0


def test_calculate_class_average_none_returns_zero():
    assert calculate_class_average(None) == 0.0


def test_calculate_class_average_non_numeric_raises_type_error():
    with pytest.raises(TypeError):
        calculate_class_average(["a", "b", "c"])


def test_calculate_class_average_non_iterable_raises_type_error():
    with pytest.raises(TypeError):
        calculate_class_average(123)
