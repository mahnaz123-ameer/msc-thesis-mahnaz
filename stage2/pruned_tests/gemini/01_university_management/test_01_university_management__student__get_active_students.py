import pytest
from student import get_active_students


def test_get_active_students_normal():
    """Test filtering with a mix of active and inactive students."""
    students = {
        "1": {"name": "Alice", "active": True},
        "2": {"name": "Bob", "active": False},
        "3": {"name": "Charlie", "active": True},
    }
    expected = {
        "1": {"name": "Alice", "active": True},
        "3": {"name": "Charlie", "active": True},
    }
    assert get_active_students(students) == expected


def test_get_active_students_all_active():
    """Test when all students are active."""
    students = {
        "101": {"name": "David", "active": True},
        "102": {"name": "Emma", "active": True},
    }
    assert get_active_students(students) == students


def test_get_active_students_all_inactive():
    """Test when all students are inactive."""
    students = {
        "201": {"name": "Frank", "active": False},
        "202": {"name": "Grace", "active": False},
    }
    assert get_active_students(students) == {}


def test_get_active_students_empty_dict():
    """Test with an empty student dictionary."""
    students = {}
    assert get_active_students(students) == {}


def test_get_active_students_missing_active_key():
    """Test that a KeyError is raised if the 'active' key is missing from a student's info."""
    students = {
        "301": {"name": "Hank"},  # missing 'active'
    }
    with pytest.raises(KeyError):
        get_active_students(students)


def test_get_active_students_invalid_input_type():
    """Test that passing a non-dictionary (e.g., list or None) raises an AttributeError."""
    with pytest.raises(AttributeError):
        get_active_students(None)

    with pytest.raises(AttributeError):
        get_active_students([("1", {"name": "Ian", "active": True})])
