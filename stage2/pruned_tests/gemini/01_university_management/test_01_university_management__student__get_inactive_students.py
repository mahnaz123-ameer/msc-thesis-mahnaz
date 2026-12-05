import pytest
from student import get_inactive_students

def test_get_inactive_students_normal():
    # Mix of active and inactive students
    students = {
        "S001": {"name": "Alice", "active": True},
        "S002": {"name": "Bob", "active": False},
        "S003": {"name": "Charlie", "active": True},
        "S004": {"name": "Diana", "active": False}
    }
    result = get_inactive_students(students)
    expected = {
        "S002": {"name": "Bob", "active": False},
        "S004": {"name": "Diana", "active": False}
    }
    assert result == expected

def test_get_inactive_students_all_active():
    # No inactive students
    students = {
        "S001": {"name": "Alice", "active": True},
        "S002": {"name": "Bob", "active": True}
    }
    result = get_inactive_students(students)
    assert result == {}

def test_get_inactive_students_all_inactive():
    # All students are inactive
    students = {
        "S001": {"name": "Alice", "active": False},
        "S002": {"name": "Bob", "active": False}
    }
    result = get_inactive_students(students)
    assert result == students

def test_get_inactive_students_empty():
    # Empty dictionary of students
    students = {}
    result = get_inactive_students(students)
    assert result == {}

def test_get_inactive_students_missing_active_key():
    # Edge case/Invalid input: dictionary structure missing the "active" key
    students = {
        "S001": {"name": "Alice"}  # Missing "active" key
    }
    with pytest.raises(KeyError):
        get_inactive_students(students)
