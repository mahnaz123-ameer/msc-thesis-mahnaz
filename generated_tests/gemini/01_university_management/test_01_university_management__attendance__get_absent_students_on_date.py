from attendance import get_absent_students_on_date
import pytest


def test_normal_case():
    records = {
        "S1": {"C101": {"2023-10-01": "absent", "2023-10-02": "present"}},
        "S2": {"C101": {"2023-10-01": "present", "2023-10-02": "absent"}},
        "S3": {"C102": {"2023-10-01": "absent"}},
    }
    result = get_absent_students_on_date(records, "C101", "2023-10-01")
    assert result == ["S1"]


def test_multiple_absent_students():
    records = {
        "S1": {"C101": {"2023-10-01": "absent"}},
        "S2": {"C101": {"2023-10-01": "absent"}},
        "S3": {"C101": {"2023-10-01": "present"}},
    }
    result = get_absent_students_on_date(records, "C101", "2023-10-01")
    assert sorted(result) == ["S1", "S2"]


def test_no_absent_students():
    records = {
        "S1": {"C101": {"2023-10-01": "present"}},
        "S2": {"C101": {"2023-10-01": "present"}},
    }
    result = get_absent_students_on_date(records, "C101", "2023-10-01")
    assert result == []


def test_course_not_in_records():
    records = {
        "S1": {"C102": {"2023-10-01": "absent"}},
    }
    result = get_absent_students_on_date(records, "C101", "2023-10-01")
    assert result == []


def test_date_not_in_course_records():
    records = {
        "S1": {"C101": {"2023-10-02": "absent"}},
    }
    result = get_absent_students_on_date(records, "C101", "2023-10-01")
    assert result == []


def test_empty_records():
    records = {}
    result = get_absent_students_on_date(records, "C101", "2023-10-01")
    assert result == []


def test_different_attendance_status():
    records = {
        "S1": {"C101": {"2023-10-01": "late"}},
        "S2": {"C101": {"2023-10-01": "excused"}},
    }
    result = get_absent_students_on_date(records, "C101", "2023-10-01")
    assert result == []
