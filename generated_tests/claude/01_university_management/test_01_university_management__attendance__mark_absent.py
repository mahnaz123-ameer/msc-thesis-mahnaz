import pytest

from attendance import mark_absent


def test_returns_true():
    assert mark_absent({}, "S1", "CS101", "2024-01-01") is True


def test_creates_student_and_course():
    records = {}
    mark_absent(records, "S1", "CS101", "2024-01-01")
    assert records == {"S1": {"CS101": {"2024-01-01": "absent"}}}


def test_adds_course_to_existing_student():
    records = {"S1": {"MA101": {"2024-01-01": "present"}}}
    mark_absent(records, "S1", "CS101", "2024-01-02")
    assert records["S1"]["CS101"] == {"2024-01-02": "absent"}
    assert records["S1"]["MA101"] == {"2024-01-01": "present"}


def test_adds_date_to_existing_course():
    records = {"S1": {"CS101": {"2024-01-01": "present"}}}
    mark_absent(records, "S1", "CS101", "2024-01-02")
    assert records["S1"]["CS101"] == {"2024-01-01": "present", "2024-01-02": "absent"}


def test_overwrites_existing_status():
    records = {"S1": {"CS101": {"2024-01-01": "present"}}}
    mark_absent(records, "S1", "CS101", "2024-01-01")
    assert records["S1"]["CS101"]["2024-01-01"] == "absent"


def test_idempotent():
    records = {}
    mark_absent(records, "S1", "CS101", "d")
    mark_absent(records, "S1", "CS101", "d")
    assert records == {"S1": {"CS101": {"d": "absent"}}}


def test_other_students_untouched():
    records = {"S2": {"CS101": {"d": "present"}}}
    mark_absent(records, "S1", "CS101", "d")
    assert records["S2"] == {"CS101": {"d": "present"}}


def test_mutates_in_place():
    records = {}
    same = records
    mark_absent(records, "S1", "C", "d")
    assert same is records
    assert "S1" in same


def test_empty_string_ids_allowed():
    records = {}
    assert mark_absent(records, "", "", "") is True
    assert records == {"": {"": {"": "absent"}}}


def test_non_string_keys():
    records = {}
    mark_absent(records, 1, 2, 3)
    assert records == {1: {2: {3: "absent"}}}


def test_none_records_raises():
    with pytest.raises(TypeError):
        mark_absent(None, "S1", "C", "d")


def test_unhashable_date_raises():
    with pytest.raises(TypeError):
        mark_absent({}, "S1", "C", ["2024-01-01"])
