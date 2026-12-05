import pytest
from grades import get_lowest_marks


def test_lowest_of_several():
    assert get_lowest_marks([45, 90, 67]) == 45


def test_single_element():
    assert get_lowest_marks([55]) == 55


def test_duplicates_of_lowest():
    assert get_lowest_marks([20, 80, 20]) == 20


def test_zero_lowest_returns_zero_not_none():
    result = get_lowest_marks([0, 50])
    assert result == 0
    assert result is not None


def test_floats():
    assert get_lowest_marks([33.5, 33.25, 70]) == 33.25


def test_negative_values():
    assert get_lowest_marks([-5, -1, -10]) == -10


def test_tuple_input():
    assert get_lowest_marks((30, 60, 45)) == 30


def test_empty_list_returns_none():
    assert get_lowest_marks([]) is None


def test_none_returns_none():
    assert get_lowest_marks(None) is None


def test_does_not_modify_input():
    marks = [3, 1, 2]
    get_lowest_marks(marks)
    assert marks == [3, 1, 2]


def test_mixed_incomparable_types_raise():
    with pytest.raises(TypeError):
        get_lowest_marks([50, "A"])
