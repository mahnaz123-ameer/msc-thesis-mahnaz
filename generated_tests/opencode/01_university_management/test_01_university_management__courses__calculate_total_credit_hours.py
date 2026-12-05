import pytest

from courses import calculate_total_credit_hours


def make_course(credits, enrolled=None):
    """Helper to build a course dictionary."""
    return {
        "credits": credits,
        "enrolled": list(enrolled) if enrolled is not None else [],
    }


def test_returns_zero_when_student_has_no_courses():
    courses = {
        "CS101": make_course(3, ["S2"]),
        "CS102": make_course(4, ["S3"]),
    }
    assert calculate_total_credit_hours(courses, "S1") == 0


def test_returns_zero_for_empty_courses():
    assert calculate_total_credit_hours({}, "S1") == 0


def test_single_course_credits():
    courses = {"CS101": make_course(3, ["S1"])}
    assert calculate_total_credit_hours(courses, "S1") == 3


def test_multiple_courses_sums_credits():
    courses = {
        "CS101": make_course(3, ["S1"]),
        "CS102": make_course(4, ["S1"]),
        "CS103": make_course(2, ["S2"]),
    }
    assert calculate_total_credit_hours(courses, "S1") == 7


def test_ignores_courses_enrolled_by_other_students():
    courses = {
        "CS101": make_course(3, ["S1"]),
        "CS102": make_course(5, ["S2", "S3"]),
        "CS103": make_course(4, ["S2"]),
    }
    assert calculate_total_credit_hours(courses, "S1") == 3


def test_counts_each_course_once_when_duplicate_enrollment_entries():
    courses = {
        "CS101": make_course(3, ["S1", "S1", "S1"]),
        "CS102": make_course(4, ["S1"]),
    }
    assert calculate_total_credit_hours(courses, "S1") == 7


def test_zero_credit_course_contributes_zero():
    courses = {
        "SEMINAR": make_course(0, ["S1"]),
        "CS101": make_course(3, ["S1"]),
    }
    assert calculate_total_credit_hours(courses, "S1") == 3


def test_can_sum_large_credit_values():
    courses = {
        "A": make_course(1000, ["S1"]),
        "B": make_course(2500, ["S1"]),
    }
    assert calculate_total_credit_hours(courses, "S1") == 3500


def test_all_enrolled_courses_counted_regardless_of_order():
    courses = {
        "CS103": make_course(1, ["S1"]),
        "CS101": make_course(3, ["S1"]),
        "CS102": make_course(4, ["S1"]),
    }
    assert calculate_total_credit_hours(courses, "S1") == 8


def test_none_student_id_not_enrolled_returns_zero():
    courses = {"CS101": make_course(3, ["S1"])}
    assert calculate_total_credit_hours(courses, None) == 0


def test_empty_string_student_id_not_enrolled_returns_zero():
    courses = {"CS101": make_course(3, ["S1"])}
    assert calculate_total_credit_hours(courses, "") == 0


def test_invalid_none_courses_raises_attribute_error():
    with pytest.raises(AttributeError):
        calculate_total_credit_hours(None, "S1")


def test_invalid_list_courses_raises_attribute_error():
    with pytest.raises(AttributeError):
        calculate_total_credit_hours([], "S1")


def test_missing_enrolled_key_raises_key_error():
    courses = {"CS101": {"credits": 3}}
    with pytest.raises(KeyError):
        calculate_total_credit_hours(courses, "S1")


def test_missing_credits_key_raises_key_error_when_student_enrolled():
    courses = {"CS101": {"enrolled": ["S1"]}}
    with pytest.raises(KeyError):
        calculate_total_credit_hours(courses, "S1")
