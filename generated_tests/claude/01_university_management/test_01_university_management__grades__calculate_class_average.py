import pytest
from grades import calculate_class_average


def test_average_of_integers():
    assert calculate_class_average([70, 80, 90]) == 80.0


def test_average_with_decimal_result():
    assert calculate_class_average([50, 55]) == 52.5


def test_average_rounded_to_two_decimals():
    assert calculate_class_average([70, 70, 71]) == 70.33


def test_single_mark():
    assert calculate_class_average([65]) == 65.0


def test_all_zero_marks():
    assert calculate_class_average([0, 0, 0]) == 0.0


def test_float_marks():
    assert calculate_class_average([45.5, 54.5]) == 50.0


def test_tuple_input():
    assert calculate_class_average((60, 80)) == 70.0


def test_empty_list_returns_zero():
    assert calculate_class_average([]) == 0.0


def test_none_returns_zero():
    assert calculate_class_average(None) == 0.0


def test_does_not_modify_input():
    marks = [10, 20, 30]
    calculate_class_average(marks)
    assert marks == [10, 20, 30]


def test_non_numeric_marks_raise():
    with pytest.raises(TypeError):
        calculate_class_average(["A", "B"])


def test_mixed_types_raise():
    with pytest.raises(TypeError):
        calculate_class_average([50, None])
