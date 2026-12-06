import pytest
from student import search_student_by_id


def test_search_student_found_normal():
    """Test searching for an existing student ID in a normal dictionary."""
    students = {
        "S001": {"name": "Alice", "age": 20},
        "S002": {"name": "Bob", "age": 22},
    }
    result = search_student_by_id(students, "S001")
    assert result == {"name": "Alice", "age": 20}


def test_search_student_not_found():
    """Test searching for a student ID that does not exist in the dictionary."""
    students = {
        "S001": {"name": "Alice", "age": 20},
        "S002": {"name": "Bob", "age": 22},
    }
    result = search_student_by_id(students, "S999")
    assert result is None


def test_search_student_empty_dictionary():
    """Test searching in an empty dictionary."""
    students = {}
    result = search_student_by_id(students, "S001")
    assert result is None


def test_search_student_integer_id():
    """Test searching using integer IDs instead of strings."""
    students = {
        101: "Charlie",
        102: "Diana",
    }
    result = search_student_by_id(students, 101)
    assert result == "Charlie"


def test_search_student_none_id():
    """Test searching with None as the student ID."""
    students = {
        None: {"name": "Unknown"},
        "S001": {"name": "Alice"},
    }
    result = search_student_by_id(students, None)
    assert result == {"name": "Unknown"}


def test_search_student_invalid_students_type():
    """Test that passing an invalid type (like a list instead of dict) raises an AttributeError."""
    students = [("S001", {"name": "Alice"})]
    with pytest.raises(AttributeError):
        search_student_by_id(students, "S001")
