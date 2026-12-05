import pytest
from student import transfer_student_program

def test_transfer_student_success():
    students = {
        101: {"name": "Alice", "program": "Computer Science"}
    }
    success, message = transfer_student_program(students, 101, "Mathematics")
    
    assert success is True
    assert message == "Program transferred"
    assert students[101]["program"] == "Mathematics"

def test_transfer_student_success_with_whitespace():
    students = {
        101: {"name": "Alice", "program": "Computer Science"}
    }
    success, message = transfer_student_program(students, 101, "  Data Science  ")
    
    assert success is True
    assert message == "Program transferred"
    assert students[101]["program"] == "Data Science"

def test_transfer_student_not_found():
    students = {
        101: {"name": "Alice", "program": "Computer Science"}
    }
    success, message = transfer_student_program(students, 999, "Mathematics")
    
    assert success is False
    assert message == "Student not found"

def test_transfer_student_empty_program():
    students = {
        101: {"name": "Alice", "program": "Computer Science"}
    }
    success, message = transfer_student_program(students, 101, "")
    
    assert success is False
    assert message == "Program name cannot be empty"
    # Ensure the program was not changed
    assert students[101]["program"] == "Computer Science"

def test_transfer_student_whitespace_only_program():
    students = {
        101: {"name": "Alice", "program": "Computer Science"}
    }
    success, message = transfer_student_program(students, 101, "   ")
    
    assert success is False
    assert message == "Program name cannot be empty"
    # Ensure the program was not changed
    assert students[101]["program"] == "Computer Science"
