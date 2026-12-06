import pytest
from student import get_total_students


def test_multiple_students():
    students = {
        "S1": {"name": "Ali", "active": True},
        "S2": {"name": "Sara", "active": True},
        "S3": {"name": "Omar", "active": False},
    }
    assert get_total_students(students) == 3


def test_single_student():
    assert get_total_students({"S1": {"name": "Ali"}}) == 1


def test_inactive_students_are_counted():
    students = {"S1": {"active": False}, "S2": {"active": False}}
    assert get_total_students(students) == 2


def test_empty_dict():
    assert get_total_students({}) == 0


def test_count_after_removal():
    students = {"S1": {}, "S2": {}}
    del students["S1"]
    assert get_total_students(students) == 1


def test_works_with_list_input():
    assert get_total_students(["S1", "S2"]) == 2


def test_none_raises():
    with pytest.raises(TypeError):
        get_total_students(None)


def test_integer_raises():
    with pytest.raises(TypeError):
        get_total_students(10)
