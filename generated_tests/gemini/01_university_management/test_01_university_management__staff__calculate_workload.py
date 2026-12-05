import pytest
from staff import calculate_workload


def test_normal_workload():
    """Test standard calculation with multiple courses present in the credit hours dictionary."""
    courses = ["CS101", "MATH201"]
    credit_hours = {"CS101": 3, "MATH201": 4, "PHYS301": 3}
    assert calculate_workload(courses, credit_hours) == 7


def test_empty_courses_list():
    """Test when the assigned courses list is empty, should return 0."""
    courses = []
    credit_hours = {"CS101": 3, "MATH201": 4}
    assert calculate_workload(courses, credit_hours) == 0


def test_course_not_in_credit_hours_dictionary():
    """Test when an assigned course is missing from the credit hours dictionary (defaults to 0)."""
    courses = ["CS101", "UNKNOWN101"]
    credit_hours = {"CS101": 3}
    assert calculate_workload(courses, credit_hours) == 3


def test_empty_credit_hours_dictionary():
    """Test when the credit hours dictionary is empty for non-empty courses."""
    courses = ["CS101", "MATH201"]
    credit_hours = {}
    assert calculate_workload(courses, credit_hours) == 0


def test_none_courses_assigned():
    """Test when courses_assigned is None (falsy value), should return 0."""
    courses = None
    credit_hours = {"CS101": 3}
    assert calculate_workload(courses, credit_hours) == 0


def test_invalid_types_for_credit_hours():
    """Test behavior when credit_hours_per_course is not a dictionary (e.g., None)."""
    courses = ["CS101"]
    credit_hours = None
    with pytest.raises(AttributeError):
        calculate_workload(courses, credit_hours)
