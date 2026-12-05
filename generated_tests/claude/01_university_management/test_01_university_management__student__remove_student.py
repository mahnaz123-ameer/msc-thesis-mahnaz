import pytest
from student import remove_student


@pytest.fixture
def students():
    return {
        "S1": {"name": "Ali", "active": True},
        "S2": {"name": "Sara", "active": True},
    }


def test_remove_existing_student(students):
    assert remove_student(students, "S1") == (True, "Student removed")
    assert "S1" not in students


def test_remove_leaves_others(students):
    remove_student(students, "S1")
    assert "S2" in students
    assert len(students) == 1


def test_remove_last_student_leaves_empty():
    students = {"S1": {"name": "Ali"}}
    remove_student(students, "S1")
    assert students == {}


def test_remove_twice_second_fails(students):
    remove_student(students, "S1")
    assert remove_student(students, "S1") == (False, "Student not found")


def test_remove_unknown_student(students):
    assert remove_student(students, "S99") == (False, "Student not found")
    assert len(students) == 2


def test_remove_from_empty_dict():
    assert remove_student({}, "S1") == (False, "Student not found")


def test_case_sensitive_id(students):
    assert remove_student(students, "s1") == (False, "Student not found")


def test_none_student_id(students):
    assert remove_student(students, None) == (False, "Student not found")


def test_none_students_raises():
    with pytest.raises(TypeError):
        remove_student(None, "S1")
