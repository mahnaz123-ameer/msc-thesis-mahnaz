import pytest
from attendance import get_overall_attendance

# We need to mock or define get_total_classes and get_present_count if they are called 
# by get_overall_attendance. Since the prompt only provides get_overall_attendance,
# we need to make sure attendance.py defines them or we mock them if necessary.
# However, the module 'attendance' is imported, so we assume get_total_classes 
# and get_present_count are part of the 'attendance' module.
# Let's monkeypatch them in attendance module for robust testing.
import attendance

@pytest.fixture(autouse=True)
def mock_helper_functions(monkeypatch):
    # Default mocks that can be overridden or relied upon
    monkeypatch.setattr(attendance, 'get_total_classes', lambda recs, s_id, c_id: recs[s_id][c_id].get('total', 10))
    monkeypatch.setattr(attendance, 'get_present_count', lambda recs, s_id, c_id: recs[s_id][c_id].get('present', 8))

def test_student_not_in_records():
    records = {
        "S1": {"CS101": {"total": 10, "present": 8}}
    }
    # Student S2 does not exist
    result = get_overall_attendance(records, "S2")
    assert result == 0.0

def test_single_course_normal_attendance():
    records = {
        "S1": {
            "CS101": {"total": 20, "present": 15}
        }
    }
    # 15 / 20 = 75.0%
    result = get_overall_attendance(records, "S1")
    assert result == 75.0

def test_multiple_courses_normal_attendance():
    records = {
        "S1": {
            "CS101": {"total": 10, "present": 10},
            "MATH101": {"total": 10, "present": 5}
        }
    }
    # Total classes = 20, Total present = 15 -> 15/20 = 75.0%
    result = get_overall_attendance(records, "S1")
    assert result == 75.0

def test_zero_total_classes(monkeypatch):
    records = {
        "S1": {
            "CS101": {"total": 0, "present": 0}
        }
    }
    monkeypatch.setattr(attendance, 'get_total_classes', lambda recs, s_id, c_id: 0)
    monkeypatch.setattr(attendance, 'get_present_count', lambda recs, s_id, c_id: 0)

    result = get_overall_attendance(records, "S1")
    assert result == 0.0

def test_empty_courses_record():
    records = {
        "S1": {}
    }
    result = get_overall_attendance(records, "S1")
    assert result == 0.0

def test_rounding_attendance(monkeypatch):
    records = {
        "S1": {
            "CS101": {"total": 3, "present": 1}
        }
    }
    # 1 / 3 = 0.33333... * 100 = 33.3333... -> rounded to 33.33
    monkeypatch.setattr(attendance, 'get_total_classes', lambda recs, s_id, c_id: 3)
    monkeypatch.setattr(attendance, 'get_present_count', lambda recs, s_id, c_id: 1)

    result = get_overall_attendance(records, "S1")
    assert result == 33.33
