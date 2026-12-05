import pytest
from attendance import calculate_attendance_percentage


def test_calculate_attendance_normal():
    # 2 present, 1 absent out of 3 classes -> 66.67%
    records = {
        "S001": {
            "CS101": {
                "2023-10-01": "present",
                "2023-10-03": "absent",
                "2023-10-05": "present"
            }
        }
    }
    assert calculate_attendance_percentage(records, "S001", "CS101") == 66.67


def test_calculate_attendance_with_late():
    # 'late' is counted as present (2 present/late, 1 absent -> 66.67%)
    records = {
        "S001": {
            "CS101": {
                "2023-10-01": "present",
                "2023-10-03": "late",
                "2023-10-05": "absent"
            }
        }
    }
    assert calculate_attendance_percentage(records, "S001", "CS101") == 66.67


def test_calculate_attendance_all_present():
    records = {
        "S001": {
            "CS101": {
                "2023-10-01": "present",
                "2023-10-03": "present"
            }
        }
    }
    assert calculate_attendance_percentage(records, "S001", "CS101") == 100.0


def test_calculate_attendance_all_absent():
    records = {
        "S001": {
            "CS101": {
                "2023-10-01": "absent",
                "2023-10-03": "excused"
            }
        }
    }
    assert calculate_attendance_percentage(records, "S001", "CS101") == 0.0


def test_calculate_attendance_empty_classes():
    # Total classes is 0
    records = {
        "S001": {
            "CS101": {}
        }
    }
    assert calculate_attendance_percentage(records, "S001", "CS101") == 0.0


def test_calculate_attendance_missing_student():
    records = {
        "S001": {
            "CS101": {
                "2023-10-01": "present"
            }
        }
    }
    # Student S002 does not exist in records
    assert calculate_attendance_percentage(records, "S002", "CS101") == 0.0


def test_calculate_attendance_missing_course():
    records = {
        "S001": {
            "CS101": {
                "2023-10-01": "present"
            }
        }
    }
    # Course CS102 does not exist for student S001
    assert calculate_attendance_percentage(records, "S001", "CS102") == 0.0
