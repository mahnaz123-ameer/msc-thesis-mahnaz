import pytest
from attendance import get_students_below_threshold

# We need to mock or ensure `calculate_attendance_percentage` is available in the module's namespace
# if it's called by get_students_below_threshold. Since we are testing attendance.py,
# we can monkeypatch `attendance.calculate_attendance_percentage` for our tests.
import attendance


def test_get_students_below_threshold_normal(monkeypatch):
    # Mock calculate_attendance_percentage to return specific percentages
    def mock_calc(records, sid, course_id):
        percentages = {
            ("stud1", "CS101"): 80,
            ("stud2", "CS101"): 60,
            ("stud3", "CS101"): 74,
        }
        return percentages.get((sid, course_id), 100)

    monkeypatch.setattr(attendance, "calculate_attendance_percentage", mock_calc)

    records = {"stud1": {}, "stud2": {}, "stud3": {}}
    result = get_students_below_threshold(records, "CS101", min_percent=75)

    # stud2 (60) and stud3 (74) are below 75
    assert sorted(result) == [("stud2", 60), ("stud3", 74)]


def test_get_students_below_threshold_custom_threshold(monkeypatch):
    def mock_calc(records, sid, course_id):
        return 50

    monkeypatch.setattr(attendance, "calculate_attendance_percentage", mock_calc)

    records = {"stud1": {}}
    # Threshold 40, percentage is 50 -> not below
    assert get_students_below_threshold(records, "CS101", min_percent=40) == []
    # Threshold 60, percentage is 50 -> below
    assert get_students_below_threshold(records, "CS101", min_percent=60) == [("stud1", 50)]


def test_get_students_below_threshold_empty_records(monkeypatch):
    def mock_calc(records, sid, course_id):
        return 0

    monkeypatch.setattr(attendance, "calculate_attendance_percentage", mock_calc)

    records = {}
    result = get_students_below_threshold(records, "CS101")
    assert result == []


def test_get_students_below_threshold_exact_threshold(monkeypatch):
    def mock_calc(records, sid, course_id):
        return 75

    monkeypatch.setattr(attendance, "calculate_attendance_percentage", mock_calc)

    records = {"stud1": {}}
    # 75 is not strictly less than 75 (< min_percent)
    result = get_students_below_threshold(records, "CS101", min_percent=75)
    assert result == []
