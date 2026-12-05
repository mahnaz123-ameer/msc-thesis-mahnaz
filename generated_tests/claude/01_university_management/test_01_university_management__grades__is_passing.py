import pytest
from grades import is_passing


def test_high_marks_passing():
    assert is_passing(85) is True


def test_at_pass_mark_passing():
    assert is_passing(40) is True


def test_just_below_pass_mark_not_passing():
    assert is_passing(39) is False


def test_float_just_below_pass_mark():
    assert is_passing(39.99) is False


def test_float_at_pass_mark():
    assert is_passing(40.0) is True


def test_zero_marks_not_passing():
    assert is_passing(0) is False


def test_full_marks_passing():
    assert is_passing(100) is True


def test_none_not_passing():
    assert is_passing(None) is False


def test_negative_marks_not_passing():
    assert is_passing(-10) is False


@pytest.mark.parametrize("marks, expected", [(39, False), (40, True), (41, True)])
def test_boundaries(marks, expected):
    assert is_passing(marks) is expected


def test_string_marks_raises():
    with pytest.raises(TypeError):
        is_passing("50")


def test_list_marks_raises():
    with pytest.raises(TypeError):
        is_passing([50])
