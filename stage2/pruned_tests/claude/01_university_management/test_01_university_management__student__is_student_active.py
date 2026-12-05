import pytest
from student import is_student_active


@pytest.fixture
def students():
    return {
        "S1": {"name": "Ali", "active": True},
        "S2": {"name": "Sara", "active": False},
    }


def test_active_student(students):
    assert is_student_active(students, "S1") is True


def test_inactive_student(students):
    assert is_student_active(students, "S2") is False


def test_unknown_student_returns_false(students):
    assert is_student_active(students, "S99") is False


def test_empty_students_returns_false():
    assert is_student_active({}, "S1") is False


def test_case_sensitive_id(students):
    assert is_student_active(students, "s1") is False


def test_none_student_id_returns_false(students):
    assert is_student_active(students, None) is False


def test_status_change_reflected(students):
    students["S1"]["active"] = False
    assert is_student_active(students, "S1") is False


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        is_student_active({"S1": {"name": "Ali"}}, "S1")


def test_none_students_raises():
    with pytest.raises(TypeError):
        is_student_active(None, "S1")
