import pytest

from attendance import get_absent_dates


def make_records():
    return {
        "S1": {
            "CS101": {
                "2024-01-01": "present",
                "2024-01-02": "absent",
                "2024-01-03": "late",
                "2024-01-04": "absent",
            },
            "MA101": {},
        }
    }


def test_returns_absent_dates_in_order():
    assert get_absent_dates(make_records(), "S1", "CS101") == ["2024-01-02", "2024-01-04"]


def test_no_absences():
    records = {"S": {"C": {"d1": "present", "d2": "late"}}}
    assert get_absent_dates(records, "S", "C") == []


def test_all_absent():
    records = {"S": {"C": {"d1": "absent", "d2": "absent"}}}
    assert get_absent_dates(records, "S", "C") == ["d1", "d2"]


def test_late_not_absent():
    records = {"S": {"C": {"d1": "late"}}}
    assert get_absent_dates(records, "S", "C") == []


def test_empty_course():
    assert get_absent_dates(make_records(), "S1", "MA101") == []


def test_unknown_student():
    assert get_absent_dates(make_records(), "S2", "CS101") == []


def test_unknown_course():
    assert get_absent_dates(make_records(), "S1", "XX") == []


def test_empty_records():
    assert get_absent_dates({}, "S1", "CS101") == []


def test_case_sensitive_status():
    records = {"S": {"C": {"d1": "Absent", "d2": "ABSENT"}}}
    assert get_absent_dates(records, "S", "C") == []


def test_returns_list_type():
    assert isinstance(get_absent_dates(make_records(), "S1", "CS101"), list)


def test_does_not_mutate():
    records = make_records()
    before = dict(records["S1"]["CS101"])
    get_absent_dates(records, "S1", "CS101")
    assert records["S1"]["CS101"] == before


def test_none_records_raises():
    with pytest.raises(TypeError):
        get_absent_dates(None, "S1", "CS101")


def test_course_value_list_raises():
    with pytest.raises(AttributeError):
        get_absent_dates({"S": {"C": ["absent"]}}, "S", "C")
