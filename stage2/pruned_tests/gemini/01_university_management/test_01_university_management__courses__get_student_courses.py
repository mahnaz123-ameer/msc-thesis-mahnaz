import pytest
from courses import get_student_courses


def test_normal_case():
    courses = {
        "CS101": {"enrolled": ["s1", "s2"]},
        "MATH201": {"enrolled": ["s1", "s3"]},
        "PHYS301": {"enrolled": ["s2", "s3"]},
    }
    result = get_student_courses(courses, "s1")
    assert sorted(result) == sorted(["CS101", "MATH201"])


def test_student_in_single_course():
    courses = {
        "CS101": {"enrolled": ["s1", "s2"]},
        "MATH201": {"enrolled": ["s2", "s3"]},
    }
    result = get_student_courses(courses, "s3")
    assert result == ["MATH201"]


def test_student_not_enrolled():
    courses = {
        "CS101": {"enrolled": ["s1", "s2"]},
        "MATH201": {"enrolled": ["s2", "s3"]},
    }
    result = get_student_courses(courses, "s99")
    assert result == []


def test_empty_courses_dict():
    courses = {}
    result = get_student_courses(courses, "s1")
    assert result == []


def test_course_with_empty_enrollment():
    courses = {
        "CS101": {"enrolled": []},
        "MATH201": {"enrolled": ["s1"]},
    }
    result = get_student_courses(courses, "s1")
    assert result == ["MATH201"]


def test_invalid_student_id_type():
    courses = {
        "CS101": {"enrolled": [1, 2]},
    }
    # Passing string when student_ids are integers
    result = get_student_courses(courses, "1")
    assert result == []


def test_matching_student_id_type():
    courses = {
        "CS101": {"enrolled": [1, 2]},
    }
    result = get_student_courses(courses, 1)
    assert result == ["CS101"]
