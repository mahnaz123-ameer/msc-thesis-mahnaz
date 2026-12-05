import pytest
from student import search_students_by_program


@pytest.fixture
def students():
    return {
        "S1": {"name": "Alice", "program": "Computer Science"},
        "S2": {"name": "Bob", "program": "Mathematics"},
        "S3": {"name": "Carol", "program": "computer science"},
    }


def test_exact_program_match(students):
    assert set(search_students_by_program(students, "Computer Science")) == {"S1", "S3"}


def test_case_insensitive(students):
    assert set(search_students_by_program(students, "MATHEMATICS")) == {"S2"}


def test_partial_program_does_not_match(students):
    assert search_students_by_program(students, "Computer") == {}


def test_no_match_returns_empty(students):
    assert search_students_by_program(students, "Physics") == {}


def test_empty_program_returns_empty(students):
    assert search_students_by_program(students, "") == {}


def test_whitespace_is_not_stripped(students):
    assert search_students_by_program(students, " Mathematics ") == {}


def test_empty_students():
    assert search_students_by_program({}, "Mathematics") == {}


def test_values_are_original_records(students):
    assert search_students_by_program(students, "mathematics")["S2"] is students["S2"]


def test_none_program_raises(students):
    with pytest.raises(AttributeError):
        search_students_by_program(students, None)


def test_missing_program_key_raises():
    with pytest.raises(KeyError):
        search_students_by_program({"S1": {"name": "X"}}, "CS")
