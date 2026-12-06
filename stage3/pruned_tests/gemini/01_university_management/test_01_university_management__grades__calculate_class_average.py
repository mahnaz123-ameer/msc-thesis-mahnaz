import pytest
from grades import calculate_class_average


def test_calculate_class_average_normal():
    # Test with a standard list of integers and floats
    assert calculate_class_average([80, 90, 100]) == 90.0
    assert calculate_class_average([75.5, 82.3, 91.0]) == 82.93


def test_calculate_class_average_single_element():
    # Test with a single mark
    assert calculate_class_average([85]) == 85.0


def test_calculate_class_average_rounding():
    # Test that the result is correctly rounded to 2 decimal places
    # 10 / 3 = 3.3333333333333335 -> 3.33
    assert calculate_class_average([3, 3, 4]) == 3.33
    # 20 / 6 = 3.3333... -> 3.33
    assert calculate_class_average([1, 2, 3, 4, 5, 5]) == 3.33


def test_calculate_class_average_empty_list():
    # Test edge case: empty list should return 0.0
    assert calculate_class_average([]) == 0.0


def test_calculate_class_average_zeros():
    # Test with all zero marks
    assert calculate_class_average([0, 0, 0]) == 0.0


def test_calculate_class_average_negative_numbers():
    # Test with negative marks (if applicable in context)
    assert calculate_class_average([-10, 10]) == 0.0


def test_calculate_class_average_invalid_input_type():
    # Test invalid inputs that raise exceptions
    with pytest.raises(TypeError):
        calculate_class_average(None)

    with pytest.raises(TypeError):
        calculate_class_average([80, "90", 100])
