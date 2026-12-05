import pytest
from student import search_students_by_name

@pytest.fixture
def sample_students():
    return {
        "S001": {"name": "Alice Smith", "age": 20},
        "S002": {"name": "Bob Jones", "age": 22},
        "S003": {"name": "Alicia Silverstone", "age": 21},
        "S004": {"name": "Charlie Brown", "age": 23}
    }

def test_search_exact_match(sample_students):
    result = search_students_by_name(sample_students, "Bob")
    assert result == {"S002": {"name": "Bob Jones", "age": 22}}

def test_search_partial_match(sample_students):
    result = search_students_by_name(sample_students, "Ali")
    assert result == {
        "S001": {"name": "Alice Smith", "age": 20},
        "S003": {"name": "Alicia Silverstone", "age": 21}
    }

def test_search_case_insensitivity(sample_students):
    result = search_students_by_name(sample_students, "chArLiE")
    assert result == {"S004": {"name": "Charlie Brown", "age": 23}}

def test_search_empty_keyword(sample_students):
    result = search_students_by_name(sample_students, "")
    # An empty string is in every name, so it should return all students
    assert result == sample_students

def test_search_no_match(sample_students):
    result = search_students_by_name(sample_students, "Zebra")
    assert result == {}

def test_search_empty_students_dict():
    result = search_students_by_name({}, "Alice")
    assert result == {}
