import pytest

from attendance import get_total_classes


def make_records():
    return {
        "S1": {
            "CS101": {"d1": "present", "d2": "absent", "d3": "late"},
            "MA101": {},
        }
    }


def test_counts_all_statuses():
    assert get_total_classes(make_records(), "S1", "CS101") == 3


def test_empty_course():
    assert get_total_classes(make_records(), "S1", "MA101") == 0


def test_unknown_student():
    assert get_total_classes(make_records(), "S2", "CS101") == 0


def test_unknown_course():
    assert get_total_classes(make_records(), "S1", "XX") == 0


def test_empty_records():
    assert get_total_classes({}, "S1", "CS101") == 0


def test_unknown_statuses_still_counted():
    assert get_total_classes({"S": {"C": {"d1": "excused", "d2": "?"}}}, "S", "C") == 2


def test_large_number():
    records = {"S": {"C": {f"d{i}": "present" for i in range(100)}}}
    assert get_total_classes(records, "S", "C") == 100


def test_returns_int():
    assert isinstance(get_total_classes(make_records(), "S1", "CS101"), int)


def test_none_records_raises():
    with pytest.raises(TypeError):
        get_total_classes(None, "S1", "CS101")


def test_course_value_none_raises():
    with pytest.raises(TypeError):
        get_total_classes({"S": {"C": None}}, "S", "C")
