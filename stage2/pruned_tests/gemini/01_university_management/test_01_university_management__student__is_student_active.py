import pytest
from student import is_student_active

def test_student_active_true():
    """Test when the student exists and is active."""
    students = {
        "S001": {"name": "Alice", "active": True},
        "S002": {"name": "Bob", "active": False}
    }
    assert is_student_active(students, "S001") is True

def test_student_active_false():
    """Test when the student exists but is inactive."""
    students = {
        "S001": {"name": "Alice", "active": True},
        "S002": {"name": "Bob", "active": False}
    }
    assert is_student_active(students, "S002") is False

def test_student_not_found():
    """Test when the student ID does not exist in the dictionary."""
    students = {
        "S001": {"name": "Alice", "active": True}
    }
    assert is_student_active(students, "S999") is False

def test_empty_students_dictionary():
    """Test with an empty students dictionary."""
    students = {}
    assert is_student_active(students, "S001") is False

def test_invalid_student_id_type():
    """Test when the student_id is of a different type (e.g., int vs str)."""
    students = {
        "1": {"name": "Alice", "active": True}
    }
    # Passing integer 1 instead of string "1"
    assert is_student_active(students, 1) is False
