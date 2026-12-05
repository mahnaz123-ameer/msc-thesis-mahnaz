import pytest

from attendance import get_students_below_threshold


def make_records():
    return {
        "S1": {"CS101": {"d1": "present", "d2": "present", "d3": "present", "d4": "present"}},
        "S2": {"CS101": {"d1": "present", "d2": "absent", "d3": "absent", "d4": "absent"}},
        "S3": {"CS101": {"d1": "present", "d2": "present", "d3": "late", "d4": "absent"}},
        "S4": {"MA101": {"d1": "present"}},
    }


def test_basic_below_threshold():
    result = get_students_below_threshold(make_records(), "CS101")
    assert ("S2", 25.0) in result
    assert all(sid != "S1" for sid, _ in result)


def test_exactly_at_threshold_not_included():
    result = get_students_below_threshold(make_records(), "CS101")
    assert all(sid != "S3" for sid, _ in result)


def test_student_not_in_course_counts_as_zero():
    result = get_students_below_threshold(make_records(), "CS101")
    assert ("S4", 0.0) in result


def test_full_result_order():
    assert get_students_below_threshold(make_records(), "CS101") == [("S2", 25.0), ("S4", 0.0)]


def test_custom_threshold_higher():
    result = get_students_below_threshold(make_records(), "CS101", min_percent=80)
    assert [sid for sid, _ in result] == ["S2", "S3", "S4"]


def test_threshold_zero_returns_empty():
    assert get_students_below_threshold(make_records(), "CS101", min_percent=0) == []


def test_threshold_above_hundred_includes_all():
    result = get_students_below_threshold(make_records(), "CS101", min_percent=101)
    assert len(result) == 4


def test_empty_records():
    assert get_students_below_threshold({}, "CS101") == []


def test_unknown_course_all_students_below():
    result = get_students_below_threshold(make_records(), "XX")
    assert result == [("S1", 0.0), ("S2", 0.0), ("S3", 0.0), ("S4", 0.0)]


def test_returns_list_of_tuples():
    result = get_students_below_threshold(make_records(), "CS101")
    assert isinstance(result, list)
    assert all(isinstance(t, tuple) and len(t) == 2 for t in result)


def test_invalid_threshold_type():
    with pytest.raises(TypeError):
        get_students_below_threshold(make_records(), "CS101", min_percent="75")


def test_none_records_raises():
    with pytest.raises(TypeError):
        get_students_below_threshold(None, "CS101")
