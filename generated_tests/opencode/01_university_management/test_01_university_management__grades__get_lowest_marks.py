import pytest

from grades import get_lowest_marks


def test_returns_lowest_mark_from_typical_list():
    assert get_lowest_marks([75, 88, 92, 60, 100]) == 60


def test_returns_lowest_mark_when_lowest_is_first():
    assert get_lowest_marks([10, 20, 30]) == 10


def test_returns_lowest_mark_when_lowest_is_last():
    assert get_lowest_marks([30, 20, 10]) == 10


def test_returns_lowest_mark_with_negative_values():
    assert get_lowest_marks([0, -5, 10, -20]) == -20


def test_returns_lowest_mark_with_float_values():
    assert get_lowest_marks([88.5, 72.25, 91.0]) == 72.25


def test_returns_single_mark_when_list_has_one_item():
    assert get_lowest_marks([83]) == 83


def test_returns_repeated_lowest_mark():
    assert get_lowest_marks([50, 50, 70]) == 50


def test_returns_zero_when_zero_is_lowest():
    assert get_lowest_marks([0, 1, 2]) == 0


def test_returns_none_for_empty_list():
    assert get_lowest_marks([]) is None


def test_returns_none_for_empty_tuple():
    assert get_lowest_marks(()) is None


def test_returns_none_for_none_input():
    assert get_lowest_marks(None) is None


@pytest.mark.parametrize("falsey_input", [0, 0.0, False, "", {}, set()])
def test_returns_none_for_falsey_inputs(falsey_input):
    assert get_lowest_marks(falsey_input) is None


def test_does_not_modify_input_list():
    marks = [88, 42, 67]
    original = marks.copy()

    get_lowest_marks(marks)

    assert marks == original


@pytest.mark.parametrize("invalid_input", [42, 3.14, object()])
def test_raises_type_error_for_non_iterable_input(invalid_input):
    with pytest.raises(TypeError):
        get_lowest_marks(invalid_input)


def test_raises_type_error_for_mixed_incomparable_types():
    with pytest.raises(TypeError):
        get_lowest_marks([85, "90"])


def test_raises_type_error_for_none_inside_list():
    with pytest.raises(TypeError):
        get_lowest_marks([70, None, 80])
