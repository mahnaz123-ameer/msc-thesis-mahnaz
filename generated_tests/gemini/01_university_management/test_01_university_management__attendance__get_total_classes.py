import pytest
from attendance import get_total_classes


def test_normal_case():
    records = {
        "S1": {
            "CS101": ["2023-10-01", "2023-10-03", "2023-10-05"]
        }
    }
    assert get_total_classes(records, "S1", "CS101") == 3


def test_multiple_students_and_courses():
    records = {
        "S1": {
            "CS101": ["2023-10-01", "2023-10-02"],
            "MATH101": ["2023-10-01"]
        },
        "S2": {
            "CS101": ["2023-10-01", "2023-10-02", "2023-10-03", "2023-10-04"]
        }
    }
    assert get_total_classes(records, "S1", "CS101") == 2
    assert get_total_classes(records, "S1", "MATH101") == 1
    assert get_total_classes(records, "S2", "CS101") == 4


def test_empty_records():
    records = {}
    assert get_total_classes(records, "S1", "CS101") == 0


def test_student_not_in_records():
    records = {
        "S2": {
            "CS101": ["2023-10-01"]
        }
    }
    assert get_total_classes(records, "S1", "CS101") == 0


def test_course_not_in_student_records():
    records = {
        "S1": {
            "MATH101": ["2023-10-01"]
        }
    }
    assert get_total_classes(records, "S1", "CS101") == 0


def test_empty_attendance_list():
    records = {
        "S1": {
            "CS101": []
        }
    }
    assert get_total_classes(records, "S1", "CS101") == 0
