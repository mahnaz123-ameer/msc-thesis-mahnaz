import pytest
from attendance import get_present_count


def test_normal_attendance_mixed_status():
    records = {
        "S1": {
            "CS101": {
                "2023-10-01": "present",
                "2023-10-03": "absent",
                "2023-10-05": "late",
                "2023-10-07": "excused",
            }
        }
    }
    # "present" (1) + "late" (1) = 2
    assert get_present_count(records, "S1", "CS101") == 2


def test_normal_attendance_all_present_or_late():
    records = {
        "S2": {
            "MATH101": {
                "class_1": "present",
                "class_2": "present",
                "class_3": "late",
            }
        }
    }
    assert get_present_count(records, "S2", "MATH101") == 3


def test_normal_attendance_none_present():
    records = {
        "S3": {
            "PHY101": {
                "class_1": "absent",
                "class_2": "excused",
            }
        }
    }
    assert get_present_count(records, "S3", "PHY101") == 0


def test_edge_case_empty_records():
    records = {}
    assert get_present_count(records, "S1", "CS101") == 0


def test_edge_case_student_not_found():
    records = {
        "S2": {
            "CS101": {
                "class_1": "present"
            }
        }
    }
    assert get_present_count(records, "S1", "CS101") == 0


def test_edge_case_course_not_found():
    records = {
        "S1": {
            "MATH101": {
                "class_1": "present"
            }
        }
    }
    assert get_present_count(records, "S1", "CS101") == 0


def test_edge_case_empty_attendance_dict():
    records = {
        "S1": {
            "CS101": {}
        }
    }
    assert get_present_count(records, "S1", "CS101") == 0


def test_invalid_status_types_ignored():
    records = {
        "S1": {
            "CS101": {
                "c1": "present",
                "c2": None,
                "c3": 1,
                "c4": "late",
                "c5": ["present"]
            }
        }
    }
    # Only exact string matches for "present" and "late" should be counted
    assert get_present_count(records, "S1", "CS101") == 2
