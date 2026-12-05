import pytest
from courses import calculate_total_credit_hours


@pytest.fixture
def courses():
    return {
        "CS101": {"name": "Intro to CS", "credits": 3, "enrolled": ["S1", "S2"], "max_students": 30, "active": True},
        "MA101": {"name": "Calculus", "credits": 4, "enrolled": ["S1"], "max_students": 30, "active": True},
        "PH101": {"name": "Physics", "credits": 2, "enrolled": ["S2"], "max_students": 30, "active": True},
        "EN101": {"name": "English", "credits": 3, "enrolled": [], "max_students": 30, "active": True},
    }


def test_student_enrolled_in_multiple_courses(courses):
    assert calculate_total_credit_hours(courses, "S1") == 7


def test_another_student_enrolled_in_multiple_courses(courses):
    assert calculate_total_credit_hours(courses, "S2") == 5


def test_student_enrolled_in_single_course():
    courses = {"CS101": {"credits": 3, "enrolled": ["S9"], "max_students": 10, "active": True}}
    assert calculate_total_credit_hours(courses, "S9") == 3


def test_student_not_enrolled_anywhere_returns_zero(courses):
    assert calculate_total_credit_hours(courses, "S99") == 0


def test_empty_courses_returns_zero():
    assert calculate_total_credit_hours({}, "S1") == 0


def test_zero_credit_course_counts_as_zero():
    courses = {
        "LAB1": {"credits": 0, "enrolled": ["S1"], "max_students": 10, "active": True},
        "CS101": {"credits": 3, "enrolled": ["S1"], "max_students": 10, "active": True},
    }
    assert calculate_total_credit_hours(courses, "S1") == 3


def test_result_is_integer_for_integer_credits(courses):
    assert isinstance(calculate_total_credit_hours(courses, "S1"), int)


def test_does_not_modify_courses(courses):
    import copy
    before = copy.deepcopy(courses)
    calculate_total_credit_hours(courses, "S1")
    assert courses == before


def test_none_student_id_returns_zero(courses):
    assert calculate_total_credit_hours(courses, None) == 0


def test_none_courses_raises():
    with pytest.raises((TypeError, AttributeError)):
        calculate_total_credit_hours(None, "S1")
