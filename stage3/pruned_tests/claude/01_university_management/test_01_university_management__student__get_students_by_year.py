import pytest
from student import get_students_by_year


@pytest.fixture
def students():
    return {
        "S1": {"name": "Alice", "year": 1},
        "S2": {"name": "Bob", "year": 2},
        "S3": {"name": "Carol", "year": 1},
        "S4": {"name": "Dan", "year": 4},
    }


def test_returns_students_of_given_year(students):
    assert set(get_students_by_year(students, 1)) == {"S1", "S3"}


def test_single_match(students):
    assert get_students_by_year(students, 4) == {"S4": students["S4"]}


def test_no_match_returns_empty(students):
    assert get_students_by_year(students, 3) == {}


def test_empty_dict():
    assert get_students_by_year({}, 1) == {}


def test_zero_and_negative_year_return_empty(students):
    assert get_students_by_year(students, 0) == {}
    assert get_students_by_year(students, -1) == {}


def test_string_year_does_not_match_int(students):
    assert get_students_by_year(students, "1") == {}


def test_none_year_returns_empty(students):
    assert get_students_by_year(students, None) == {}


def test_float_year_equal_to_int_matches(students):
    assert set(get_students_by_year(students, 2.0)) == {"S2"}


def test_does_not_mutate_input(students):
    before = {k: dict(v) for k, v in students.items()}
    get_students_by_year(students, 1)
    assert students == before


def test_missing_year_key_raises():
    with pytest.raises(KeyError):
        get_students_by_year({"S1": {"name": "X"}}, 1)


def test_none_students_raises():
    with pytest.raises(AttributeError):
        get_students_by_year(None, 1)
