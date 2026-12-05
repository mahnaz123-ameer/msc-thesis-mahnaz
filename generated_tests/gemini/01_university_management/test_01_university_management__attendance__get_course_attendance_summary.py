import pytest
from unittest.mock import patch
from attendance import get_course_attendance_summary

# Helper to mock calculate_attendance_percentage since it's called within get_course_attendance_summary
@pytest.fixture
def mock_calculate_percentage():
    with patch("attendance.calculate_attendance_percentage") as mock_calc:
        yield mock_calc

def test_get_course_attendance_summary_normal(mock_calculate_percentage):
    records = {
        "s1": {"CS101": [True, True]},
        "s2": {"CS101": [True, False]},
        "s3": {"MATH101": [True, True]}  # Different course, should be ignored for CS101
    }
    
    # Mock return values for s1 and s2 for course CS101
    mock_calculate_percentage.side_effect = lambda recs, sid, cid: 100.0 if sid == "s1" else 50.0

    summary = get_course_attendance_summary(records, "CS101")

    assert summary == {
        "total_students": 2,
        "average_attendance": 75.0,
        "highest": 100.0,
        "lowest": 50.0,
        "eligible_count": 1,
    }
    assert mock_calculate_percentage.call_count == 2

def test_get_course_attendance_summary_all_eligible(mock_calculate_percentage):
    records = {
        "s1": {"CS101": [True]},
        "s2": {"CS101": [True, True]},
    }
    mock_calculate_percentage.return_value = 85.5

    summary = get_course_attendance_summary(records, "CS101")

    assert summary == {
        "total_students": 2,
        "average_attendance": 85.5,
        "highest": 85.5,
        "lowest": 85.5,
        "eligible_count": 2,
    }

def test_get_course_attendance_summary_no_students_in_course(mock_calculate_percentage):
    records = {
        "s1": {"MATH101": [True]},
        "s2": {"PHYS101": [False]},
    }

    summary = get_course_attendance_summary(records, "CS101")

    assert summary == {}
    mock_calculate_percentage.assert_not_called()

def test_get_course_attendance_summary_empty_records(mock_calculate_percentage):
    records = {}

    summary = get_course_attendance_summary(records, "CS101")

    assert summary == {}
    mock_calculate_percentage.assert_not_called()

def test_get_course_attendance_summary_single_student(mock_calculate_percentage):
    records = {
        "s1": {"CS101": [True, False, True]}
    }
    mock_calculate_percentage.return_value = 66.67

    summary = get_course_attendance_summary(records, "CS101")

    assert summary == {
        "total_students": 1,
        "average_attendance": 66.67,
        "highest": 66.67,
        "lowest": 66.67,
        "eligible_count": 0,
    }

def test_get_course_attendance_summary_boundary_eligibility(mock_calculate_percentage):
    records = {
        "s1": {"CS101": []},
        "s2": {"CS101": []}
    }
    # Exactly 75.0 should be eligible, just below 75.0 should not
    mock_calculate_percentage.side_effect = [75.0, 74.99]

    summary = get_course_attendance_summary(records, "CS101")

    assert summary == {
        "total_students": 2,
        "average_attendance": 74.995, # (75.0 + 74.99) / 2 = 74.995 -> rounded to 2 decimals
        "highest": 75.0,
        "lowest": 74.99,
        "eligible_count": 1,
    }
