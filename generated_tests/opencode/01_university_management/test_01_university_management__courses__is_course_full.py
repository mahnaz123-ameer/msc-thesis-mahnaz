from courses import is_course_full

import pytest


def test_course_not_full_returns_false():
    courses = {
        "CS101": {"enrolled": ["alice", "bob"], "max_students": 3},
    }
    assert is_course_full(courses, "CS101") is False


def test_course_full_at_exact_capacity_returns_true():
    courses = {
        "CS101": {"enrolled": ["alice", "bob", "charlie"], "max_students": 3},
    }
    assert is_course_full(courses, "CS101") is True


def test_course_over_capacity_returns_true():
    courses = {
        "CS101": {"enrolled": ["a", "b", "c", "d"], "max_students": 3},
    }
    assert is_course_full(courses, "CS101") is True


def test_course_id_not_found_returns_false():
    courses = {
        "CS101": {"enrolled": ["alice"], "max_students": 2},
    }
    assert is_course_full(courses, "MATH999") is False


def test_empty_courses_returns_false():
    assert is_course_full({}, "CS101") is False


def test_empty_enrolled_list_not_full():
    courses = {
        "CS101": {"enrolled": [], "max_students": 10},
    }
    assert is_course_full(courses, "CS101") is False


def test_max_students_zero_is_full_when_empty():
    courses = {
        "CS101": {"enrolled": [], "max_students": 0},
    }
    assert is_course_full(courses, "CS101") is True


def test_single_seat_course_full():
    courses = {
        "CS101": {"enrolled": ["alice"], "max_students": 1},
    }
    assert is_course_full(courses, "CS101") is True


def test_single_seat_course_not_full():
    courses = {
        "CS101": {"enrolled": [], "max_students": 1},
    }
    assert is_course_full(courses, "CS101") is False


def test_checks_only_requested_course():
    courses = {
        "CS101": {"enrolled": ["a", "b"], "max_students": 2},
        "CS102": {"enrolled": ["a"], "max_students": 2},
    }
    assert is_course_full(courses, "CS101") is True
    assert is_course_full(courses, "CS102") is False


def test_none_course_id_not_present_returns_false():
    courses = {
        "CS101": {"enrolled": ["alice"], "max_students": 2},
    }
    assert is_course_full(courses, None) is False


def test_courses_none_raises_typeerror():
    with pytest.raises(TypeError):
        is_course_full(None, "CS101")


def test_missing_enrolled_key_raises_keyerror():
    courses = {"CS101": {"max_students": 3}}
    with pytest.raises(KeyError):
        is_course_full(courses, "CS101")


def test_missing_max_students_key_raises_keyerror():
    courses = {"CS101": {"enrolled": ["alice"]}}
    with pytest.raises(KeyError):
        is_course_full(courses, "CS101")


def test_enrolled_none_raises_typeerror():
    courses = {"CS101": {"enrolled": None, "max_students": 3}}
    with pytest.raises(TypeError):
        is_course_full(courses, "CS101")


def test_max_students_none_raises_typeerror():
    courses = {"CS101": {"enrolled": ["alice"], "max_students": None}}
    with pytest.raises(TypeError):
        is_course_full(courses, "CS101")
