from grades import is_second_class
import pytest


def test_second_class_lower_boundary_inclusive():
    assert is_second_class(3.0) is True


def test_second_class_typical_value():
    assert is_second_class(3.25) is True


def test_second_class_upper_boundary_exclusive():
    assert is_second_class(3.5) is False


def test_second_class_just_below_upper_boundary():
    assert is_second_class(3.49) is True


def test_second_class_just_below_lower_boundary():
    assert is_second_class(2.99) is False


def test_second_class_well_below_range():
    assert is_second_class(2.0) is False


def test_second_class_well_above_range():
    assert is_second_class(4.0) is False


def test_second_class_zero():
    assert is_second_class(0.0) is False


def test_second_class_negative_value():
    assert is_second_class(-1.0) is False


def test_second_class_integer_input_within_range():
    assert is_second_class(3) is True


def test_second_class_integer_input_outside_range():
    assert is_second_class(4) is False


def test_second_class_float_precision_near_boundary():
    assert is_second_class(3.499999999) is True


def test_second_class_string_input_raises_type_error():
    with pytest.raises(TypeError):
        is_second_class("3.2")


def test_second_class_none_input_raises_type_error():
    with pytest.raises(TypeError):
        is_second_class(None)


def test_second_class_list_input_raises_type_error():
    with pytest.raises(TypeError):
        is_second_class([3.2])
