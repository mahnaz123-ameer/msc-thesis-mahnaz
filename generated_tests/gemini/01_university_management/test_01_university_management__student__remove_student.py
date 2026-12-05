from student import remove_student
import pytest

def test_remove_student_success():
    """Test successfully removing an existing student."""
    students = {
        101: {"name": "Alice", "major": "Computer Science"},
        102: {"name": "Bob", "major": "Mathematics"}
    }
    
    success, message = remove_student(students, 101)
    
    assert success is True
    assert message == "Student removed"
    assert 101 not in students
    assert 102 in students
    assert len(students) == 1

def test_remove_student_not_found():
    """Test attempting to remove a student ID that does not exist."""
    students = {
        101: {"name": "Alice", "major": "Computer Science"}
    }
    
    success, message = remove_student(students, 999)
    
    assert success is False
    assert message == "Student not found"
    assert len(students) == 1
    assert 101 in students

def test_remove_student_empty_dictionary():
    """Test attempting to remove a student from an empty dictionary."""
    students = {}
    
    success, message = remove_student(students, 101)
    
    assert success is False
    assert message == "Student not found"
    assert len(students) == 0

def test_remove_student_different_key_types():
    """Test removal when student IDs are strings instead of integers."""
    students = {
        "S001": {"name": "Charlie", "major": "Physics"}
    }
    
    # Success case with string key
    success, message = remove_student(students, "S001")
    assert success is True
    assert message == "Student removed"
    assert len(students) == 0

    # Not found case where key type differs
    students = {
        101: {"name": "Dave", "major": "Chemistry"}
    }
    success, message = remove_student(students, "101")
    assert success is False
    assert message == "Student not found"
    assert len(students) == 1
