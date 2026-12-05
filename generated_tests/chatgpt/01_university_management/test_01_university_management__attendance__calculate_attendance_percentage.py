import pytest
from attendance import calculate_attendance_percentage


def test_counts_present_and_late_as_attended():
    records = {"S1": {"C1": {"d1": "present", "d2": "late", "d3": "absent"}}}
    assert calculate_attendance_percentage(records, "S1", "C1") == 66.67


def test_rounds_percentage_to_two_decimal_places():
    records = {"S1": {"C1": {"d1": "present", "d2": "absent", "d3": "absent"}}}
    assert calculate_attendance_percentage(records, "S1", "C1") == 33.33


def test_all_present_returns_one_hundred_percent():
    records = {"S1": {"C1": {"d1": "present", "d2": "late"}}}
    assert calculate_attendance_percentage(records, "S1", "C1") == 100.0


def test_empty_course_returns_zero():
    assert calculate_attendance_percentage({"S1": {"C1": {}}}, "S1", "C1") == 0.0


@pytest.mark.parametrize(("records", "student_id", "course_id"), [
    ({}, "S1", "C1"),
    ({"S1": {}}, "S1", "C1"),
])
def test_missing_student_or_course_returns_zero(records, student_id, course_id):
    assert calculate_attendance_percentage(records, student_id, course_id) == 0.0


def test_unknown_status_is_not_counted_as_attended():
    records = {"S1": {"C1": {"d1": "excused", "d2": "absent"}}}
    assert calculate_attendance_percentage(records, "S1", "C1") == 0.0
