import pytest
from student import reactivate_student


def test_reactivate_student_success():
    """Test successfully reactivating an inactive student."""
    students = {
        "S001": {"name": "Alice", "active": False}
    }
    success, message = reactivate_student(students, "S001")
    
    assert success is True
    assert message == "Student reactivated"
    assert students["S001"]["active"] is True


def test_reactivate_student_not_found():
    """Test attempting to reactivate a student ID that does not exist."""
    students = {
        "S001": {"name": "Alice", "active": False}
    }
    success, message = reactivate_student(students, "S999")
    
    assert success is False
    assert message == "Student not found"


def test_reactivate_student_already_active():
    """Test attempting to reactivate a student who is already active."""
    students = {
        "S001": {"name": "Alice", "active": True}
    }
    success, message = reactivate_student(students, "S001")
    
    assert success is False
    assert message == "Student already active"
    assert students["S001"]["active"] is True


def test_reactivate_student_empty_database():
    """Test reactivating from an empty student dictionary."""
    students = {}
    success, message = reactivate_student(students, "S001")
    
    assert success is False
    assert message == "Student not found"


def test_reactivate_student_none_id():
    """Test reactivating with None as the student_id when not in database."""
    students = {
        "S001": {"name": "Alice", "active": False}
    }
    success, message = reactivate_student(students, None)
    
    assert success is False
    assert message == "Student not found"
