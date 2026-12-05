import pytest
from student import get_total_active_students


def test_empty_students_dictionary():
    """Test with an empty dictionary of students."""
    students = {}
    assert get_total_active_students(students) == 0


def test_all_active_students():
    """Test when all students in the dictionary are active."""
    students = {
        1: {"name": "Alice", "active": True},
        2: {"name": "Bob", "active": True},
    }
    assert get_total_active_students(students) == 2


def test_all_inactive_students():
    """Test when all students in the dictionary are inactive."""
    students = {
        1: {"name": "Charlie", "active": False},
        2: {"name": "Diana", "active": False},
    }
    assert get_total_active_students(students) == 0


def test_mixed_active_and_inactive_students():
    """Test with a mix of active and inactive students."""
    students = {
        1: {"name": "Alice", "active": True},
        2: {"name": "Bob", "active": False},
        3: {"name": "Charlie", "active": True},
        4: {"name": "Diana", "active": False},
    }
    assert get_total_active_students(students) == 2


def test_missing_active_key_raises_key_error():
    """Test that a KeyError is raised if the 'active' key is missing from a student record."""
    students = {
        1: {"name": "Alice"}  # Missing 'active' key
    }
    with pytest.raises(KeyError):
        get_total_active_students(students)


def test_invalid_input_type_not_dictionary():
    """Test that passing a non-dictionary (like a list) raises an AttributeError."""
    students = [
        {"name": "Alice", "active": True}
    ]
    with pytest.raises(AttributeError):
        get_total_active_students(students)
