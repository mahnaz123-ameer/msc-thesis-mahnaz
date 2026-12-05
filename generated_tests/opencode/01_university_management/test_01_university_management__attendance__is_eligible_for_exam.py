import pytest

from attendance import is_eligible_for_exam


def _build_records(student_id, course_id, statuses):
    """Build a minimal attendance records dict for one student/course."""
    dates = {f"2026-01-{i + 1:02d}": status for i, status in enumerate(statuses)}
    return {student_id: {course_id: dates}}


def test_eligible_when_above_default_threshold():
    # 4 present out of 5 = 80%
    records = _build_records("S1", "C101", ["present", "present", "present", "present", "absent"])
    assert is_eligible_for_exam(records, "S1", "C101") is True


def test_not_eligible_when_below_default_threshold():
    # 2 present out of 5 = 40%
    records = _build_records("S1", "C101", ["present", "present", "absent", "absent", "absent"])
    assert is_eligible_for_exam(records, "S1", "C101") is False


def test_eligible_exactly_at_default_threshold():
    # 3 present out of 4 = 75% (boundary)
    records = _build_records("S1", "C101", ["present", "present", "present", "absent"])
    assert is_eligible_for_exam(records, "S1", "C101") is True


def test_eligible_with_custom_min_percent():
    # 1 present out of 2 = 50%, custom threshold 50%
    records = _build_records("S1", "C101", ["present", "absent"])
    assert is_eligible_for_exam(records, "S1", "C101", min_percent=50) is True


def test_not_eligible_with_custom_min_percent():
    # 1 present out of 2 = 50%, custom threshold 60%
    records = _build_records("S1", "C101", ["present", "absent"])
    assert is_eligible_for_exam(records, "S1", "C101", min_percent=60) is False


def test_late_counts_as_present_for_eligibility():
    # 1 present + 2 late out of 4 = 75%
    records = _build_records("S1", "C101", ["present", "late", "late", "absent"])
    assert is_eligible_for_exam(records, "S1", "C101") is True


def test_all_present_is_eligible():
    records = _build_records("S1", "C101", ["present", "present", "present"])
    assert is_eligible_for_exam(records, "S1", "C101") is True


def test_all_absent_is_not_eligible():
    records = _build_records("S1", "C101", ["absent", "absent", "absent"])
    assert is_eligible_for_exam(records, "S1", "C101") is False


def test_empty_records_returns_false():
    assert is_eligible_for_exam({}, "S1", "C101") is False


def test_student_not_found_returns_false():
    records = _build_records("S2", "C101", ["present", "present", "present"])
    assert is_eligible_for_exam(records, "S1", "C101") is False


def test_course_not_found_returns_false():
    records = _build_records("S1", "C999", ["present", "present", "present"])
    assert is_eligible_for_exam(records, "S1", "C101") is False


def test_empty_course_records_returns_false_for_default_threshold():
    records = {"S1": {"C101": {}}}
    assert is_eligible_for_exam(records, "S1", "C101") is False


def test_empty_course_records_eligible_when_min_percent_zero():
    records = {"S1": {"C101": {}}}
    assert is_eligible_for_exam(records, "S1", "C101", min_percent=0) is True


def test_min_percent_zero_makes_any_attendance_eligible():
    records = _build_records("S1", "C101", ["absent", "absent"])
    assert is_eligible_for_exam(records, "S1", "C101", min_percent=0) is True


def test_min_percent_hundred_requires_perfect_attendance():
    records_all_present = _build_records("S1", "C101", ["present", "present"])
    records_one_absent = _build_records("S1", "C101", ["present", "absent"])
    assert is_eligible_for_exam(records_all_present, "S1", "C101", min_percent=100) is True
    assert is_eligible_for_exam(records_one_absent, "S1", "C101", min_percent=100) is False


def test_checks_correct_course_for_student():
    records = {
        "S1": {
            "C101": {"2026-01-01": "absent", "2026-01-02": "absent"},
            "C102": {"2026-01-01": "present", "2026-01-02": "present"},
        }
    }
    assert is_eligible_for_exam(records, "S1", "C101") is False
    assert is_eligible_for_exam(records, "S1", "C102") is True


def test_invalid_records_none_raises_type_error():
    with pytest.raises(TypeError):
        is_eligible_for_exam(None, "S1", "C101")


def test_invalid_min_percent_type_raises_type_error():
    records = _build_records("S1", "C101", ["present", "present"])
    with pytest.raises(TypeError):
        is_eligible_for_exam(records, "S1", "C101", min_percent="75")
