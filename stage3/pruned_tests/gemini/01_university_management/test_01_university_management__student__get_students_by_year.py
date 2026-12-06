import pytest
from student import get_students_by_year

def test_get_students_by_year_normal():
    """Test retrieving students for a year with multiple matches."""
    students = {
        "s1": {"name": "Alice", "year": 1},
        "s2": {"name": "Bob", "year": 2},
        "s3": {"name": "Charlie", "year": 1},
    }
    result = get_students_by_year(students, 1)
    expected = {
        "s1": {"name": "Alice", "year": 1},
        "s3": {"name": "Charlie", "year": 1},
    }
    assert result == expected

def test_get_students_by_year_single_match():
    """Test retrieving students when only one student matches the year."""
    students = {
        "s1": {"name": "Alice", "year": 1},
        "s2": {"name": "Bob", "year": 2},
    }
    result = get_students_by_year(students, 2)
    expected = {
        "s2": {"name": "Bob", "year": 2},
    }
    assert result == expected

def test_get_students_by_year_no_match():
    """Test retrieving students when no students match the given year."""
    students = {
        "s1": {"name": "Alice", "year": 1},
        "s2": {"name": "Bob", "year": 2},
    }
    result = get_students_by_year(students, 3)
    assert result == {}

def test_get_students_by_year_empty_input():
    """Test retrieving students from an empty student dictionary."""
    students = {}
    result = get_students_by_year(students, 1)
    assert result == {}

def test_get_students_by_year_different_types():
    """Test handling different data types for years (e.g., string vs int)."""
    students = {
        "s1": {"name": "Alice", "year": "1"},
        "s2": {"name": "Bob", "year": 1},
    }
    # Python strict typing means integer 1 != string "1"
    result_int = get_students_by_year(students, 1)
    assert result_int == {"s2": {"name": "Bob", "year": 1}}

    result_str = get_students_by_year(students, "1")
    assert result_str == {"s1": {"name": "Alice", "year": "1"}}
