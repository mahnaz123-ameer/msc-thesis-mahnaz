import pytest
from student import deactivate_student


def test_deactivate_student_success():
    """Test successfully deactivating an active student."""
    students = {
        "S001": {"name": "Alice", "active": True}
    }
    success, message = deactivate_student(students, "S001")
    
    assert success is True
    assert message == "Student deactivated"
    assert students["S001"]["active"] is False


def test_deactivate_student_not_found():
    """Test deactivating a student ID that does not exist in the dictionary."""
    students = {
        "S001": {"name": "Alice", "active": True}
    }
    success, message = deactivate_student(students, "S999")
    
    assert success is False
    assert message == "Student not found"


def test_deactivate_student_already_inactive():
    """Test deactivating a student who is already inactive."""
    students = {
        "S001": {"name": "Alice", "active": False}
    }
    success, message = deactivate_student(students, "S001")
    
    assert success is False
    assert message == "Student already inactive"
    assert students["S001"]["active"] is False


def test_deactivate_student_empty_dict():
    """Test deactivating a student from an empty students dictionary."""
    students = {}
    success, message = deactivate_student(students, "S001")
    
    assert success is False
    assert message == "Student not found"
