from courses import get_available_seats

import pytest


def test_available_seats_with_some_enrolled():
    courses = {
        "CS101": {"max_students": 30, "enrolled": ["alice", "bob", "carol"]},
    }
    assert get_available_seats(courses, "CS101") == 27


def test_available_seats_with_no_enrolled():
    courses = {
        "MATH201": {"max_students": 25, "enrolled": []},
    }
    assert get_available_seats(courses, "MATH201") == 25


def test_available_seats_course_full_returns_zero():
    courses = {
        "ENG101": {"max_students": 2, "enrolled": ["alice", "bob"]},
    }
    assert get_available_seats(courses, "ENG101") == 0


def test_available_seats_over_enrolled_returns_negative():
    courses = {
        "CS101": {"max_students": 2, "enrolled": ["alice", "bob", "carol"]},
    }
    assert get_available_seats(courses, "CS101") == -1


def test_available_seats_course_not_found_returns_zero():
    courses = {
        "CS101": {"max_students": 30, "enrolled": ["alice"]},
    }
    assert get_available_seats(courses, "CS999") == 0


def test_available_seats_empty_courses_returns_zero():
    assert get_available_seats({}, "CS101") == 0


def test_available_seats_zero_max_students():
    courses = {
        "CS101": {"max_students": 0, "enrolled": []},
    }
    assert get_available_seats(courses, "CS101") == 0


def test_available_seats_selects_correct_course():
    courses = {
        "CS101": {"max_students": 30, "enrolled": ["alice"]},
        "CS102": {"max_students": 20, "enrolled": ["bob", "carol", "dave"]},
        "CS103": {"max_students": 10, "enrolled": []},
    }
    assert get_available_seats(courses, "CS102") == 17


def test_available_seats_invalid_courses_none_raises_type_error():
    with pytest.raises(TypeError):
        get_available_seats(None, "CS101")


def test_available_seats_missing_max_students_key_raises_key_error():
    courses = {
        "CS101": {"enrolled": ["alice", "bob"]},
    }
    with pytest.raises(KeyError):
        get_available_seats(courses, "CS101")


def test_available_seats_missing_enrolled_key_raises_key_error():
    courses = {
        "CS101": {"max_students": 30},
    }
    with pytest.raises(KeyError):
        get_available_seats(courses, "CS101")


def test_available_seats_enrolled_not_sized_raises_type_error():
    courses = {
        "CS101": {"max_students": 30, "enrolled": None},
    }
    with pytest.raises(TypeError):
        get_available_seats(courses, "CS101")


def test_available_seats_non_numeric_max_students_raises_type_error():
    courses = {
        "CS101": {"max_students": "30", "enrolled": ["alice", "bob"]},
    }
    with pytest.raises(TypeError):
        get_available_seats(courses, "CS101")
