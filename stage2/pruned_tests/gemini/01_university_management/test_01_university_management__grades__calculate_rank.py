import pytest
from grades import calculate_rank


def test_normal_case_unique_marks():
    marks = [50, 90, 70, 80, 60]
    # Sorted descending: [90, 80, 70, 60, 50]
    # Ranks: 90->1, 80->2, 70->3, 60->4, 50->5
    assert calculate_rank(marks, 90) == 1
    assert calculate_rank(marks, 80) == 2
    assert calculate_rank(marks, 70) == 3
    assert calculate_rank(marks, 50) == 5


def test_normal_case_duplicate_marks():
    marks = [80, 90, 80, 70, 90]
    # Sorted descending: [90, 90, 80, 80, 70]
    # .index() returns the first occurrence
    assert calculate_rank(marks, 90) == 1
    assert calculate_rank(marks, 80) == 3


def test_edge_case_single_element():
    marks = [85]
    assert calculate_rank(marks, 85) == 1


def test_edge_case_negative_and_zero_marks():
    marks = [-10, 0, 50, -5]
    # Sorted descending: [50, 0, -5, -10]
    assert calculate_rank(marks, 50) == 1
    assert calculate_rank(marks, 0) == 2
    assert calculate_rank(marks, -5) == 3
    assert calculate_rank(marks, -10) == 4


def test_invalid_input_empty_marks_list():
    assert calculate_rank([], 85) is None


def test_invalid_input_student_marks_not_in_list():
    marks = [50, 60, 70]
    assert calculate_rank(marks, 100) is None
    assert calculate_rank(marks, 55) is None
