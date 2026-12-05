import pytest
from student import reactivate_student


@pytest.fixture
def students():
    return {
        "S001": {"name": "Alice", "active": False},
        "S002": {"name": "Bob", "active": True},
    }


def test_reactivate_inactive_student(students):
    assert reactivate_student(students, "S001") == (True, "Student reactivated")
    assert students["S001"]["active"] is True


def test_reactivate_already_active(students):
    assert reactivate_student(students, "S002") == (False, "Student already active")
    assert students["S002"]["active"] is True


def test_reactivate_twice(students):
    reactivate_student(students, "S001")
    assert reactivate_student(students, "S001") == (False, "Student already active")


def test_reactivate_does_not_touch_other_fields(students):
    reactivate_student(students, "S001")
    assert students["S001"]["name"] == "Alice"
    assert students["S002"] == {"name": "Bob", "active": True}


def test_reactivate_unknown_student(students):
    assert reactivate_student(students, "S999") == (False, "Student not found")


def test_reactivate_empty_dict():
    assert reactivate_student({}, "S001") == (False, "Student not found")


def test_reactivate_none_id(students):
    assert reactivate_student(students, None) == (False, "Student not found")


def test_reactivate_missing_active_key_raises():
    with pytest.raises(KeyError):
        reactivate_student({"S1": {"name": "X"}}, "S1")


def test_reactivate_none_students_raises():
    with pytest.raises(TypeError):
        reactivate_student(None, "S001")
