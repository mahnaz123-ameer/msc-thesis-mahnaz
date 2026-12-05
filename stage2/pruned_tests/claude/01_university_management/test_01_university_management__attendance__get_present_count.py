import pytest

from attendance import get_present_count


def make_records():
    return {
        "S1": {
            "CS101": {"d1": "present", "d2": "absent", "d3": "late", "d4": "present"},
            "MA101": {},
        }
    }


def test_counts_present_and_late():
    assert get_present_count(make_records(), "S1", "CS101") == 3


def test_empty_course():
    assert get_present_count(make_records(), "S1", "MA101") == 0


def test_all_absent():
    assert get_present_count({"S": {"C": {"d1": "absent", "d2": "absent"}}}, "S", "C") == 0


def test_only_late():
    assert get_present_count({"S": {"C": {"d1": "late"}}}, "S", "C") == 1


def test_unknown_status_ignored():
    assert get_present_count({"S": {"C": {"d1": "excused", "d2": "present"}}}, "S", "C") == 1


def test_case_sensitive():
    assert get_present_count({"S": {"C": {"d1": "PRESENT"}}}, "S", "C") == 0


def test_unknown_student():
    assert get_present_count(make_records(), "S2", "CS101") == 0


def test_unknown_course():
    assert get_present_count(make_records(), "S1", "XX") == 0


def test_empty_records():
    assert get_present_count({}, "S1", "CS101") == 0


def test_returns_int():
    assert isinstance(get_present_count(make_records(), "S1", "CS101"), int)


def test_none_records_raises():
    with pytest.raises(TypeError):
        get_present_count(None, "S1", "CS101")


def test_course_value_list_raises():
    with pytest.raises(AttributeError):
        get_present_count({"S": {"C": ["present"]}}, "S", "C")
