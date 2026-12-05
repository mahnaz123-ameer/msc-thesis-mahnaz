import pytest
from grades import get_highest_marks


def test_highest_of_several():
    assert get_highest_marks([45, 90, 67]) == 90


def test_single_element():
    assert get_highest_marks([55]) == 55


def test_duplicates_of_highest():
    assert get_highest_marks([80, 80, 20]) == 80


def test_all_zeros_returns_zero_not_none():
    result = get_highest_marks([0, 0])
    assert result == 0
    assert result is not None


def test_floats():
    assert get_highest_marks([88.5, 88.25, 70]) == 88.5


def test_negative_values():
    assert get_highest_marks([-5, -1, -10]) == -1


def test_tuple_input():
    assert get_highest_marks((30, 60, 45)) == 60


def test_empty_list_returns_none():
    assert get_highest_marks([]) is None


def test_none_returns_none():
    assert get_highest_marks(None) is None


def test_does_not_modify_input():
    marks = [3, 1, 2]
    get_highest_marks(marks)
    assert marks == [3, 1, 2]


def test_mixed_incomparable_types_raise():
    with pytest.raises(TypeError):
        get_highest_marks([50, "A"])
