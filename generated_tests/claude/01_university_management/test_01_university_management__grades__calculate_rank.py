import pytest
from grades import calculate_rank


def test_top_student_rank_one():
    assert calculate_rank([70, 90, 80], 90) == 1


def test_middle_student():
    assert calculate_rank([70, 90, 80], 80) == 2


def test_last_student():
    assert calculate_rank([70, 90, 80], 70) == 3


def test_single_student():
    assert calculate_rank([55], 55) == 1


def test_ties_share_best_rank():
    assert calculate_rank([90, 80, 90, 70], 90) == 1


def test_rank_after_ties():
    assert calculate_rank([90, 90, 80], 80) == 3


def test_student_not_in_list_returns_none():
    assert calculate_rank([70, 80], 75) is None


def test_empty_list_returns_none():
    assert calculate_rank([], 50) is None


def test_none_list_returns_none():
    assert calculate_rank(None, 50) is None


def test_float_marks():
    assert calculate_rank([88.5, 92.25, 70.0], 88.5) == 2


def test_int_float_equality():
    assert calculate_rank([80.0, 90], 80) == 2


def test_negative_marks():
    assert calculate_rank([-5, 0, 10], -5) == 3


def test_does_not_modify_input():
    marks = [70, 90, 80]
    calculate_rank(marks, 80)
    assert marks == [70, 90, 80]


def test_tuple_input():
    assert calculate_rank((60, 50, 40), 40) == 3


def test_mixed_types_raises_type_error():
    with pytest.raises(TypeError):
        calculate_rank([70, "80", 90], 70)


def test_none_student_marks_not_in_list():
    assert calculate_rank([70, 80], None) is None
