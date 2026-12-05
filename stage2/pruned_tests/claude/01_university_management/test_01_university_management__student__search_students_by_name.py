import pytest
from student import search_students_by_name


@pytest.fixture
def students():
    return {
        "S1": {"name": "Alice Johnson"},
        "S2": {"name": "Bob Smith"},
        "S3": {"name": "alicia Keys"},
        "S4": {"name": "Charlie Brown"},
    }


def test_partial_match(students):
    assert set(search_students_by_name(students, "ali")) == {"S1", "S3"}


def test_case_insensitive_keyword(students):
    assert set(search_students_by_name(students, "SMITH")) == {"S2"}


def test_full_name_match(students):
    assert search_students_by_name(students, "Charlie Brown") == {"S4": students["S4"]}


def test_match_in_middle_of_name(students):
    assert set(search_students_by_name(students, "own")) == {"S4"}


def test_no_match_returns_empty(students):
    assert search_students_by_name(students, "Zed") == {}


def test_empty_keyword_matches_all(students):
    assert search_students_by_name(students, "") == students


def test_space_keyword_matches_names_with_spaces(students):
    assert len(search_students_by_name(students, " ")) == 4


def test_empty_students():
    assert search_students_by_name({}, "a") == {}


def test_does_not_mutate_input(students):
    before = {k: dict(v) for k, v in students.items()}
    search_students_by_name(students, "ali")
    assert students == before


def test_none_keyword_raises(students):
    with pytest.raises(AttributeError):
        search_students_by_name(students, None)


def test_int_keyword_raises(students):
    with pytest.raises(AttributeError):
        search_students_by_name(students, 5)


def test_missing_name_key_raises():
    with pytest.raises(KeyError):
        search_students_by_name({"S1": {"email": "x@y.z"}}, "a")
