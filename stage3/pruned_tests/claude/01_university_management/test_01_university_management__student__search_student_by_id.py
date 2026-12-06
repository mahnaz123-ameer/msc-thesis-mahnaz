import pytest
from student import search_student_by_id


@pytest.fixture
def students():
    return {
        "S1": {"name": "Ali", "active": True},
        "S2": {"name": "Sara", "active": False},
    }


def test_found_student(students):
    assert search_student_by_id(students, "S1") == {"name": "Ali", "active": True}


def test_returns_same_object(students):
    assert search_student_by_id(students, "S2") is students["S2"]


def test_unknown_student_returns_none(students):
    assert search_student_by_id(students, "S99") is None


def test_empty_students_returns_none():
    assert search_student_by_id({}, "S1") is None


def test_case_sensitive_id(students):
    assert search_student_by_id(students, "s1") is None


def test_none_student_id_returns_none(students):
    assert search_student_by_id(students, None) is None


def test_does_not_add_entry(students):
    search_student_by_id(students, "S99")
    assert "S99" not in students


def test_unhashable_id_raises(students):
    with pytest.raises(TypeError):
        search_student_by_id(students, ["S1"])


def test_none_students_raises():
    with pytest.raises(AttributeError):
        search_student_by_id(None, "S1")
