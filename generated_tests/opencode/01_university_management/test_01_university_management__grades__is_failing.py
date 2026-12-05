import pytest

from grades import is_failing


def test_failing_when_marks_below_passing_threshold():
    assert is_failing(30) is True


def test_failing_when_marks_just_below_passing_threshold():
    assert is_failing(39) is True


def test_not_failing_when_marks_equal_passing_threshold():
    assert is_failing(40) is False


def test_not_failing_when_marks_above_passing_threshold():
    assert is_failing(75) is False


def test_not_failing_when_marks_are_maximum():
    assert is_failing(100) is False


def test_failing_when_marks_are_zero():
    assert is_failing(0) is True


def test_failing_when_marks_are_negative():
    assert is_failing(-10) is True


def test_failing_when_marks_are_float_below_threshold():
    assert is_failing(39.9) is True


def test_not_failing_when_marks_are_float_at_threshold():
    assert is_failing(40.0) is False


def test_not_failing_when_marks_are_float_above_threshold():
    assert is_failing(40.1) is False


def test_failing_when_marks_are_none():
    assert is_failing(None) is True


def test_invalid_string_input_raises_type_error():
    with pytest.raises(TypeError):
        is_failing("50")


def test_invalid_list_input_raises_type_error():
    with pytest.raises(TypeError):
        is_failing([40])


def test_invalid_dict_input_raises_type_error():
    with pytest.raises(TypeError):
        is_failing({"marks": 40})
