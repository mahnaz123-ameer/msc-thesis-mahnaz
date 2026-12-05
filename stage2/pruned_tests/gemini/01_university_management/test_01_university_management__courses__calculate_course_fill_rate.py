import pytest
from courses import calculate_course_fill_rate


def test_course_not_found():
    courses = {
        "CS101": {
            "max_students": 30,
            "enrolled": ["alice", "bob"]
        }
    }
    assert calculate_course_fill_rate(courses, "MATH101") is None


def test_zero_max_students():
    courses = {
        "CS101": {
            "max_students": 0,
            "enrolled": []
        }
    }
    assert calculate_course_fill_rate(courses, "CS101") == 0.0


def test_zero_max_students_with_enrolled():
    # Edge case: max_students is 0, but students somehow enrolled
    courses = {
        "CS101": {
            "max_students": 0,
            "enrolled": ["alice"]
        }
    }
    assert calculate_course_fill_rate(courses, "CS101") == 0.0


def test_normal_fill_rate():
    courses = {
        "CS101": {
            "max_students": 40,
            "enrolled": ["alice", "bob", "charlie"]
        }
    }
    # 3 / 40 * 100 = 7.5
    assert calculate_course_fill_rate(courses, "CS101") == 7.5


def test_full_course():
    courses = {
        "CS101": {
            "max_students": 2,
            "enrolled": ["alice", "bob"]
        }
    }
    # 2 / 2 * 100 = 100.0
    assert calculate_course_fill_rate(courses, "CS101") == 100.0


def test_rounding_fill_rate():
    courses = {
        "CS101": {
            "max_students": 3,
            "enrolled": ["alice"]
        }
    }
    # 1 / 3 * 100 = 33.3333... should round to 33.33
    assert calculate_course_fill_rate(courses, "CS101") == 33.33
