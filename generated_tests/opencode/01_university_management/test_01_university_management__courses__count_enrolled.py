from courses import count_enrolled

import pytest


def test_count_enrolled_returns_number_of_students():
    courses = {
        "CS101": {"enrolled": ["alice", "bob", "carol"]},
        "MATH201": {"enrolled": ["dave"]},
    }

    assert count_enrolled(courses, "CS101") == 3


def test_count_enrolled_returns_zero_for_empty_enrollment():
    courses = {"CS101": {"enrolled": []}}

    assert count_enrolled(courses, "CS101") == 0


def test_count_enrolled_returns_zero_when_course_not_found():
    courses = {"CS101": {"enrolled": ["alice", "bob"]}}

    assert count_enrolled(courses, "CS999") == 0


def test_count_enrolled_returns_zero_for_empty_courses():
    assert count_enrolled({}, "CS101") == 0


def test_count_enrolled_counts_only_requested_course():
    courses = {
        "CS101": {"enrolled": ["alice", "bob"]},
        "CS102": {"enrolled": ["carol", "dave", "erin"]},
    }

    assert count_enrolled(courses, "CS101") == 2
    assert count_enrolled(courses, "CS102") == 3


def test_count_enrolled_with_tuple_enrollment():
    courses = {"CS101": {"enrolled": ("alice", "bob")}}

    assert count_enrolled(courses, "CS101") == 2


def test_count_enrolled_raises_type_error_for_none_courses():
    with pytest.raises(TypeError):
        count_enrolled(None, "CS101")


def test_count_enrolled_raises_key_error_when_enrolled_missing():
    courses = {"CS101": {"title": "Intro to CS"}}

    with pytest.raises(KeyError):
        count_enrolled(courses, "CS101")


def test_count_enrolled_raises_type_error_for_non_sized_enrolled():
    courses = {"CS101": {"enrolled": None}}

    with pytest.raises(TypeError):
        count_enrolled(courses, "CS101")


def test_count_enrolled_raises_type_error_for_unhashable_course_id():
    courses = {"CS101": {"enrolled": ["alice"]}}

    with pytest.raises(TypeError):
        count_enrolled(courses, ["CS101"])
