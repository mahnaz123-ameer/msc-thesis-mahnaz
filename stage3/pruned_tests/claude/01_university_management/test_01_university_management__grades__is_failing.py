import pytest
from grades import is_failing




def test_just_below_pass_mark_failing():
    assert is_failing(39) is True


def test_float_just_below_pass_mark():
    assert is_failing(39.99) is True


def test_at_pass_mark_not_failing():
    assert is_failing(40) is False


def test_high_marks_not_failing():
    assert is_failing(95) is False




def test_negative_marks_failing():
    assert is_failing(-5) is True


def test_none_is_failing():
    assert is_failing(None) is True




def test_string_marks_raises():
    with pytest.raises(TypeError):
        is_failing("30")


def test_list_marks_raises():
    with pytest.raises(TypeError):
        is_failing([30])
