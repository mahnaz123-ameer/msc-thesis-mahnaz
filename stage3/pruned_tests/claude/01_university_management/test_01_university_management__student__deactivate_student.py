import pytest
from student import deactivate_student


@pytest.fixture
def students():
    return {
        "S001": {"name": "Alice", "active": True},
        "S002": {"name": "Bob", "active": False},
    }


def test_deactivate_active_student(students):
    assert deactivate_student(students, "S001") == (True, "Student deactivated")
    assert students["S001"]["active"] is False


def test_deactivate_keeps_student_record(students):
    deactivate_student(students, "S001")
    assert "S001" in students
    assert students["S001"]["name"] == "Alice"


def test_deactivate_does_not_affect_other_students(students):
    deactivate_student(students, "S001")
    assert students["S002"] == {"name": "Bob", "active": False}


def test_deactivate_already_inactive(students):
    assert deactivate_student(students, "S002") == (False, "Student already inactive")
    assert students["S002"]["active"] is False


def test_deactivate_twice(students):
    deactivate_student(students, "S001")
    assert deactivate_student(students, "S001") == (False, "Student already inactive")


def test_deactivate_unknown_student(students):
    assert deactivate_student(students, "S999") == (False, "Student not found")


def test_deactivate_empty_dict():
    assert deactivate_student({}, "S001") == (False, "Student not found")


def test_deactivate_none_id(students):
    assert deactivate_student(students, None) == (False, "Student not found")


def test_deactivate_id_is_case_sensitive(students):
    assert deactivate_student(students, "s001") == (False, "Student not found")
    assert students["S001"]["active"] is True


def test_deactivate_missing_active_key_raises():
    with pytest.raises(KeyError):
        deactivate_student({"S1": {"name": "X"}}, "S1")


def test_deactivate_none_students_raises():
    with pytest.raises(TypeError):
        deactivate_student(None, "S001")
