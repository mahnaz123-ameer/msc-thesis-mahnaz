import pytest

from attendance import get_overall_attendance


def make_records():
    return {
        "S1": {
            "CS101": {"d1": "present", "d2": "absent"},
            "MA101": {"d1": "late", "d2": "present", "d3": "absent", "d4": "present"},
        },
        "S2": {},
        "S3": {"CS101": {}},
    }


def test_overall_across_courses():
    # 6 total, 4 present -> 66.67
    assert get_overall_attendance(make_records(), "S1") == 66.67


def test_weighted_not_averaged():
    records = {"S": {"A": {"d1": "present"}, "B": {"d1": "absent", "d2": "absent", "d3": "absent"}}}
    assert get_overall_attendance(records, "S") == 25.0


def test_single_course_full():
    records = {"S": {"A": {"d1": "present", "d2": "late"}}}
    assert get_overall_attendance(records, "S") == 100.0


def test_all_absent():
    records = {"S": {"A": {"d1": "absent"}}}
    assert get_overall_attendance(records, "S") == 0.0


def test_unknown_student():
    assert get_overall_attendance(make_records(), "S99") == 0.0


def test_student_with_no_courses():
    assert get_overall_attendance(make_records(), "S2") == 0.0


def test_student_with_empty_course():
    assert get_overall_attendance(make_records(), "S3") == 0.0


def test_empty_records():
    assert get_overall_attendance({}, "S1") == 0.0


def test_returns_float():
    assert isinstance(get_overall_attendance(make_records(), "S1"), float)


def test_none_records_raises():
    with pytest.raises(TypeError):
        get_overall_attendance(None, "S1")
