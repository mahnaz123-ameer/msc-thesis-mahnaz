import pytest
import courses
from courses import calculate_total_credit_hours


def test_calculate_total_credit_hours_multiple_courses():
    course_catalog = {
        "CS101": {"credits": 3, "students": ["S001", "S002"], "enrolled": ["S001", "S002"]},
        "MATH201": {"credits": 4, "students": ["S001"], "enrolled": ["S001"]},
        "ENG102": {"credits": 2, "students": ["S002"], "enrolled": ["S002"]},
    }
    assert calculate_total_credit_hours(course_catalog, "S001") == 7


def test_calculate_total_credit_hours_single_course():
    course_catalog = {
        "CS101": {"credits": 3, "students": ["S001"], "enrolled": ["S001"]},
        "MATH201": {"credits": 4, "students": ["S002"], "enrolled": ["S002"]},
    }
    assert calculate_total_credit_hours(course_catalog, "S001") == 3


def test_calculate_total_credit_hours_student_not_enrolled():
    course_catalog = {
        "CS101": {"credits": 3, "students": ["S001"], "enrolled": ["S001"]},
        "MATH201": {"credits": 4, "students": ["S002"], "enrolled": ["S002"]},
    }
    assert calculate_total_credit_hours(course_catalog, "S999") == 0


def test_calculate_total_credit_hours_empty_courses():
    assert calculate_total_credit_hours({}, "S001") == 0


def test_calculate_total_credit_hours_zero_credits():
    course_catalog = {
        "SEM001": {"credits": 0, "students": ["S001"], "enrolled": ["S001"]},
        "LAB001": {"credits": 0, "students": ["S001"], "enrolled": ["S001"]},
    }
    assert calculate_total_credit_hours(course_catalog, "S001") == 0


def test_calculate_total_credit_hours_float_credits():
    course_catalog = {
        "PHYS101": {"credits": 3.5, "students": ["S001"], "enrolled": ["S001"]},
        "CHEM101": {"credits": 1.5, "students": ["S001"], "enrolled": ["S001"]},
    }
    assert calculate_total_credit_hours(course_catalog, "S001") == pytest.approx(5.0)


def test_calculate_total_credit_hours_multiple_students_filtered():
    course_catalog = {
        "CS101": {"credits": 3, "students": ["S001", "S002", "S003"], "enrolled": ["S001", "S002", "S003"]},
        "CS102": {"credits": 4, "students": ["S002", "S003"], "enrolled": ["S002", "S003"]},
        "CS103": {"credits": 3, "students": ["S003"], "enrolled": ["S003"]},
    }
    assert calculate_total_credit_hours(course_catalog, "S001") == 3
    assert calculate_total_credit_hours(course_catalog, "S002") == 7
    assert calculate_total_credit_hours(course_catalog, "S003") == 10


def test_calculate_total_credit_hours_unrelated_course_missing_credits():
    course_catalog = {
        "CS101": {"credits": 3, "students": ["S001"], "enrolled": ["S001"]},
        "BROKEN": {"students": ["S002"], "enrolled": ["S002"]},  # Missing 'credits'
    }
    assert calculate_total_credit_hours(course_catalog, "S001") == 3


def test_calculate_total_credit_hours_enrolled_course_missing_credits_raises_key_error():
    course_catalog = {
        "CS101": {"students": ["S001"], "enrolled": ["S001"]},  # Missing 'credits'
    }
    with pytest.raises(KeyError):
        calculate_total_credit_hours(course_catalog, "S001")


def test_calculate_total_credit_hours_non_numeric_credits_raises_type_error():
    course_catalog = {
        "CS101": {"credits": "three", "students": ["S001"], "enrolled": ["S001"]},
    }
    with pytest.raises(TypeError):
        calculate_total_credit_hours(course_catalog, "S001")


def test_calculate_total_credit_hours_none_credits_raises_type_error():
    course_catalog = {
        "CS101": {"credits": None, "students": ["S001"], "enrolled": ["S001"]},
    }
    with pytest.raises(TypeError):
        calculate_total_credit_hours(course_catalog, "S001")


def test_calculate_total_credit_hours_none_courses_raises_error():
    with pytest.raises((TypeError, AttributeError)):
        calculate_total_credit_hours(None, "S001")


def test_calculate_total_credit_hours_with_mocked_student_courses(monkeypatch):
    course_catalog = {
        "CS101": {"credits": 3},
        "MATH201": {"credits": 5},
    }
    monkeypatch.setattr(courses, "get_student_courses", lambda c, sid: ["CS101", "MATH201"])
    assert calculate_total_credit_hours(course_catalog, "any_student") == 8


def test_calculate_total_credit_hours_missing_course_id_raises_key_error(monkeypatch):
    course_catalog = {
        "CS101": {"credits": 3},
    }
    monkeypatch.setattr(courses, "get_student_courses", lambda c, sid: ["NONEXISTENT_COURSE"])
    with pytest.raises(KeyError):
        calculate_total_credit_hours(course_catalog, "S001")
