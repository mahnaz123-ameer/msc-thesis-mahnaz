import pytest
from student import get_total_students

def test_get_total_students_normal():
    # Test with a standard list of students
    students = ["Alice", "Bob", "Charlie"]
    assert get_total_students(students) == 3

def test_get_total_students_empty_list():
    # Test with an empty list
    students = []
    assert get_total_students(students) == 0

def test_get_total_students_different_iterables():
    # Test with a tuple of students
    students_tuple = ("Alice", "Bob")
    assert get_total_students(students_tuple) == 2

    # Test with a set of students
    students_set = {"Alice", "Bob", "Charlie"}
    assert get_total_students(students_set) == 3

def test_get_total_students_invalid_input_none():
    # Test with None, which should raise a TypeError because len() does not accept None
    with pytest.raises(TypeError):
        get_total_students(None)

def test_get_total_students_invalid_input_int():
    # Test with an integer, which should raise a TypeError because len() does not accept int
    with pytest.raises(TypeError):
        get_total_students(123)
