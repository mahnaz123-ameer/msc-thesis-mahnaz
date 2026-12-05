import pytest
from courses import get_course_credits


def test_get_course_credits_success():
    courses = {
        "CS101": {"title": "Intro to Computer Science", "credits": 4},
        "MATH201": {"title": "Calculus I", "credits": 3},
    }
    assert get_course_credits(courses, "CS101") == 4
    assert get_course_credits(courses, "MATH201") == 3


def test_get_course_credits_not_found():
    courses = {
        "CS101": {"title": "Intro to Computer Science", "credits": 4},
    }
    assert get_course_credits(courses, "NONEXISTENT") is None


def test_get_course_credits_empty_courses():
    courses = {}
    assert get_course_credits(courses, "CS101") is None


def test_get_course_credits_zero_credits():
    courses = {
        "SEM001": {"title": "Orientation Seminar", "credits": 0},
    }
    assert get_course_credits(courses, "SEM001") == 0


def test_get_course_credits_float_credits():
    courses = {
        "LAB101": {"title": "Physics Lab", "credits": 1.5},
    }
    assert get_course_credits(courses, "LAB101") == 1.5


def test_get_course_credits_integer_course_id():
    courses = {
        101: {"title": "Intro Course", "credits": 3},
        202: {"title": "Advanced Course", "credits": 4},
    }
    assert get_course_credits(courses, 101) == 3
    assert get_course_credits(courses, 999) is None


def test_get_course_credits_missing_credits_key():
    courses = {
        "CS101": {"title": "Intro to Computer Science"},
    }
    with pytest.raises(KeyError):
        get_course_credits(courses, "CS101")


def test_get_course_credits_invalid_courses_type():
    with pytest.raises(TypeError):
        get_course_credits(None, "CS101")
