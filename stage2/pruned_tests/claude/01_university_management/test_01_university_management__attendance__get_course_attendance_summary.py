import pytest

from attendance import get_course_attendance_summary


def make_records():
    return {
        "S1": {"CS101": {"d1": "present", "d2": "present", "d3": "present", "d4": "present"}},
        "S2": {"CS101": {"d1": "present", "d2": "absent", "d3": "late", "d4": "absent"}},
        "S3": {"CS101": {"d1": "absent", "d2": "absent", "d3": "absent", "d4": "present"}},
        "S4": {"MA101": {"d1": "present"}},
    }


def test_summary_values():
    s = get_course_attendance_summary(make_records(), "CS101")
    assert s == {
        "total_students": 3,
        "average_attendance": 58.33,
        "highest": 100.0,
        "lowest": 25.0,
        "eligible_count": 1,
    }


def test_summary_keys():
    s = get_course_attendance_summary(make_records(), "CS101")
    assert set(s) == {"total_students", "average_attendance", "highest", "lowest", "eligible_count"}


def test_single_student():
    s = get_course_attendance_summary(make_records(), "MA101")
    assert s["total_students"] == 1
    assert s["average_attendance"] == 100.0
    assert s["highest"] == s["lowest"] == 100.0
    assert s["eligible_count"] == 1


def test_eligibility_boundary_75_inclusive():
    records = {"S": {"C": {"d1": "present", "d2": "present", "d3": "present", "d4": "absent"}}}
    assert get_course_attendance_summary(records, "C")["eligible_count"] == 1


def test_unknown_course_returns_empty_dict():
    assert get_course_attendance_summary(make_records(), "XX") == {}


def test_empty_records():
    assert get_course_attendance_summary({}, "CS101") == {}


def test_student_with_empty_course_counts_as_zero():
    records = {"S1": {"C": {}}, "S2": {"C": {"d1": "present"}}}
    s = get_course_attendance_summary(records, "C")
    assert s["total_students"] == 2
    assert s["lowest"] == 0.0
    assert s["average_attendance"] == 50.0
    assert s["eligible_count"] == 1


def test_all_zero():
    records = {"S1": {"C": {"d": "absent"}}, "S2": {"C": {"d": "absent"}}}
    s = get_course_attendance_summary(records, "C")
    assert s["average_attendance"] == 0.0
    assert s["eligible_count"] == 0


def test_none_records_raises():
    with pytest.raises(TypeError):
        get_course_attendance_summary(None, "CS101")
