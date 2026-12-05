import pytest

from courses import get_course_credits


def test_get_course_credits_returns_credits_for_existing_course():
    courses = {
        "CS101": {"name": "Intro to CS", "credits": 3},
        "MATH201": {"name": "Calculus", "credits": 4},
    }

    assert get_course_credits(courses, "CS101") == 3
    assert get_course_credits(courses, "MATH201") == 4


def test_get_course_credits_returns_none_for_missing_course():
    courses = {
        "CS101": {"name": "Intro to CS", "credits": 3},
    }

    assert get_course_credits(courses, "CS999") is None


def test_get_course_credits_returns_none_for_empty_courses():
    assert get_course_credits({}, "CS101") is None


def test_get_course_credits_returns_zero_credits():
    courses = {
        "PE100": {"name": "Yoga", "credits": 0},
    }

    assert get_course_credits(courses, "PE100") == 0


def test_get_course_credits_with_non_string_course_id():
    courses = {
        101: {"name": "Intro to CS", "credits": 3},
    }

    assert get_course_credits(courses, 101) == 3
    assert get_course_credits(courses, 999) is None


def test_get_course_credits_with_none_course_id():
    courses = {
        "CS101": {"name": "Intro to CS", "credits": 3},
    }

    assert get_course_credits(courses, None) is None


def test_get_course_credits_with_float_credits():
    courses = {
        "CS101": {"name": "Intro to CS", "credits": 1.5},
    }

    assert get_course_credits(courses, "CS101") == 1.5


def test_get_course_credits_invalid_courses_type_raises_type_error():
    with pytest.raises(TypeError):
        get_course_credits(None, "CS101")


def test_get_course_credits_missing_credits_key_raises_key_error():
    courses = {
        "CS101": {"name": "Intro to CS"},
    }

    with pytest.raises(KeyError):
        get_course_credits(courses, "CS101")
