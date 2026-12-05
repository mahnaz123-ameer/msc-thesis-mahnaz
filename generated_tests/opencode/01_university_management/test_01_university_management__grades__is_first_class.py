from grades import is_first_class

import pytest


def test_is_first_class_returns_true_for_cgpa_above_threshold():
    assert is_first_class(3.8) is True


def test_is_first_class_returns_false_for_cgpa_below_threshold():
    assert is_first_class(3.2) is False


def test_is_first_class_returns_true_for_exact_threshold():
    assert is_first_class(3.5) is True


def test_is_first_class_returns_false_for_value_just_below_threshold():
    assert is_first_class(3.49) is False


def test_is_first_class_returns_true_for_value_just_above_threshold():
    assert is_first_class(3.51) is True


def test_is_first_class_returns_false_for_zero():
    assert is_first_class(0.0) is False


def test_is_first_class_returns_false_for_negative_cgpa():
    assert is_first_class(-0.5) is False


def test_is_first_class_returns_true_for_maximum_typical_cgpa():
    assert is_first_class(4.0) is True


def test_is_first_class_accepts_integer_input():
    assert is_first_class(4) is True
    assert is_first_class(3) is False


def test_is_first_class_raises_type_error_for_none():
    with pytest.raises(TypeError):
        is_first_class(None)


def test_is_first_class_raises_type_error_for_string():
    with pytest.raises(TypeError):
        is_first_class("3.7")


def test_is_first_class_raises_type_error_for_list():
    with pytest.raises(TypeError):
        is_first_class([3.7])
