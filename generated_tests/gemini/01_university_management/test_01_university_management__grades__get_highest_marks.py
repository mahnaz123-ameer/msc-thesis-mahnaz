import pytest
from grades import get_highest_marks


def test_normal_case():
    marks = [45, 89, 72, 95, 60]
    assert get_highest_marks(marks) == 95


def test_single_element():
    marks = [85]
    assert get_highest_marks(marks) == 85


def test_all_negative_numbers():
    marks = [-10, -3, -45, -2]
    assert get_highest_marks(marks) == -2


def test_mixed_positive_and_negative():
    marks = [-20, 0, 45, 12, -5]
    assert get_highest_marks(marks) == 45


def test_duplicate_maximum_values():
    marks = [78, 95, 95, 62, 88]
    assert get_highest_marks(marks) == 95


def test_floating_point_marks():
    marks = [78.5, 92.3, 92.2, 88.0]
    assert get_highest_marks(marks) == 92.3


def test_empty_list():
    marks = []
    assert get_highest_marks(marks) is None
