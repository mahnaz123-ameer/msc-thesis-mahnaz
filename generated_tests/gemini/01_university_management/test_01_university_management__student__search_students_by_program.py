import pytest
from student import search_students_by_program

@pytest.fixture
def sample_students():
    return {
        "S001": {"name": "Alice", "program": "Computer Science"},
        "S002": {"name": "Bob", "program": "Mathematics"},
        "S003": {"name": "Charlie", "program": "computer science"},
        "S004": {"name": "Diana", "program": "Physics"}
    }

def test_search_students_normal_case(sample_students):
    result = search_students_by_program(sample_students, "Computer Science")
    expected = {
        "S001": {"name": "Alice", "program": "Computer Science"},
        "S003": {"name": "Charlie", "program": "computer science"}
    }
    assert result == expected

def test_search_students_case_insensitivity(sample_students):
    result_upper = search_students_by_program(sample_students, "MATHEMATICS")
    expected = {
        "S002": {"name": "Bob", "program": "Mathematics"}
    }
    assert result_upper == expected

def test_search_students_no_matches(sample_students):
    result = search_students_by_program(sample_students, "Biology")
    assert result == {}

def test_search_students_empty_dictionary():
    result = search_students_by_program({}, "Computer Science")
    assert result == {}

def test_search_students_empty_program_string(sample_students):
    # If the program to search is an empty string, it should match students with an empty program string if any exist
    students_with_empty = {
        "S005": {"name": "Eve", "program": ""}
    }
    result = search_students_by_program(students_with_empty, "")
    expected = {
        "S005": {"name": "Eve", "program": ""}
    }
    assert result == expected

def test_search_students_missing_program_key():
    # If a student dictionary is missing the "program" key, it should raise a KeyError
    faulty_students = {
        "S001": {"name": "Alice"}
    }
    with pytest.raises(KeyError):
        search_students_by_program(faulty_students, "Computer Science")
