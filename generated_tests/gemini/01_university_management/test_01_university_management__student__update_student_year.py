import pytest
from student import update_student_year


def test_update_student_year_success():
    """Test successfully updating a student's year."""
    students = {
        101: {"name": "Alice", "year": 1}
    }
    success, message = update_student_year(students, 101, 2)
    
    assert success is True
    assert message == "Year updated"
    assert students[101]["year"] == 2


@pytest.mark.parametrize("invalid_year", [0, -1, 6, 7])
def test_update_student_year_invalid_year(invalid_year):
    """Test updating with years outside the valid range [1, 6]."""
    students = {
        101: {"name": "Alice", "year": 2}
    }
    success, message = update_student_year(students, 101, invalid_year)
    
    assert success is False
    assert message == "Invalid year"
    # Ensure the year was not modified
    assert students[101]["year"] == 2


@pytest.mark.parametrize("boundary_year", [1, 6])
def test_update_student_year_boundary_values(boundary_year):
    """Test updating with exact boundary values (1 and 6)."""
    students = {
        101: {"name": "Alice", "year": 3}
    }
    success, message = update_student_year(students, 101, boundary_year)
    
    assert success is True
    assert message == "Year updated"
    assert students[101]["year"] == boundary_year


def test_update_student_year_student_not_found():
    """Test updating a student ID that does not exist in the dictionary."""
    students = {
        101: {"name": "Alice", "year": 1}
    }
    success, message = update_student_year(students, 999, 3)
    
    assert success is False
    assert message == "Student not found"


def test_update_student_year_empty_dictionary():
    """Test updating when the students dictionary is empty."""
    students = {}
    success, message = update_student_year(students, 101, 2)
    
    assert success is False
    assert message == "Student not found"
