import pytest
from attendance import get_absent_dates


def test_student_and_course_exist_with_absences():
    records = {
        "S1": {
            "C1": {
                "2023-10-01": "present",
                "2023-10-02": "absent",
                "2023-10-03": "absent",
            }
        }
    }
    result = get_absent_dates(records, "S1", "C1")
    assert sorted(result) == ["2023-10-02", "2023-10-03"]


def test_student_and_course_exist_no_absences():
    records = {
        "S1": {
            "C1": {
                "2023-10-01": "present",
                "2023-10-02": "present",
            }
        }
    }
    result = get_absent_dates(records, "S1", "C1")
    assert result == []


def test_student_not_in_records():
    records = {
        "S2": {
            "C1": {
                "2023-10-01": "absent",
            }
        }
    }
    result = get_absent_dates(records, "S1", "C1")
    assert result == []


def test_course_not_in_student_records():
    records = {
        "S1": {
            "C2": {
                "2023-10-01": "absent",
            }
        }
    }
    result = get_absent_dates(records, "S1", "C1")
    assert result == []


def test_empty_records():
    records = {}
    result = get_absent_dates(records, "S1", "C1")
    assert result == []


def test_mixed_status_types_and_empty_dates():
    records = {
        "S1": {
            "C1": {
                "2023-10-01": "absent",
                "2023-10-02": "present",
                "2023-10-03": "excused",
                "2023-10-04": "absent",
            }
        }
    }
    result = get_absent_dates(records, "S1", "C1")
    assert sorted(result) == ["2023-10-01", "2023-10-04"]
