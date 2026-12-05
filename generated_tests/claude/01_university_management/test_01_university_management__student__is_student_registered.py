import pytest
from student import is_student_registered


@pytest.fixture
def students():
    return {
        "S1": {"name": "Ali", "active": True},
        "S2": {"name": "Sara", "active": False},
    }


def test_registered_student(students):
    assert is_student_registered(students, "S1") is True


def test_inactive_student_still_registered(students):
    assert is_student_registered(students, "S2") is True


def test_unregistered_student(students):
    assert is_student_registered(students, "S99") is False


def test_empty_students():
    assert is_student_registered({}, "S1") is False


def test_case_sensitive_id(students):
    assert is_student_registered(students, "s1") is False


def test_int_vs_string_id():
    assert is_student_registered({"1": {}}, 1) is False
    assert is_student_registered({1: {}}, 1) is True


def test_none_student_id(students):
    assert is_student_registered(students, None) is False


def test_unhashable_id_raises(students):
    with pytest.raises(TypeError):
        is_student_registered(students, ["S1"])


def test_none_students_raises():
    with pytest.raises(TypeError):
        is_student_registered(None, "S1")
