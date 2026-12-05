import pytest

from grades import get_highest_marks


def test_returns_highest_mark():
    assert get_highest_marks([45, 78, 92, 61]) == 92


def test_returns_single_mark():
    assert get_highest_marks([75]) == 75


def test_returns_highest_mark_with_duplicates():
    assert get_highest_marks([80, 95, 80, 95, 70]) == 95


def test_handles_negative_marks():
    assert get_highest_marks([-20, -5, -15]) == -5


def test_handles_floating_point_marks():
    assert get_highest_marks([72.5, 88.25, 64.0]) == 88.25


def test_handles_mixed_numeric_marks():
    assert get_highest_marks([70, 85.5, 90]) == 90


def test_returns_none_for_empty_list():
    assert get_highest_marks([]) is None


def test_returns_none_for_empty_tuple():
    assert get_highest_marks(()) is None


def test_accepts_tuple_of_marks():
    assert get_highest_marks((55, 89, 76)) == 89


def test_accepts_generator_of_marks():
    marks = (mark for mark in [60, 99, 72])
    assert get_highest_marks(marks) == 99


def test_does_not_modify_input_list():
    marks = [70, 85, 60]
    original = marks.copy()

    get_highest_marks(marks)

    assert marks == original


def test_none_input_raises_type_error():
    with pytest.raises(TypeError):
        get_highest_marks(None)


def test_non_iterable_input_raises_type_error():
    with pytest.raises(TypeError):
        get_highest_marks(85)


def test_incomparable_values_raise_type_error():
    with pytest.raises(TypeError):
        get_highest_marks([90, "A"])


def test_list_containing_none_raises_type_error():
    with pytest.raises(TypeError):
        get_highest_marks([90, None])
