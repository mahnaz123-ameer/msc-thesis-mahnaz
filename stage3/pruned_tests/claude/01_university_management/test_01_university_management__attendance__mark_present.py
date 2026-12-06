import pytest

from attendance import mark_present


def test_returns_true():
    assert mark_present({}, "S1", "CS101", "2024-01-01") is True


def test_creates_student_and_course():
    records = {}
    mark_present(records, "S1", "CS101", "2024-01-01")
    assert records == {"S1": {"CS101": {"2024-01-01": "present"}}}


def test_adds_course_to_existing_student():
    records = {"S1": {"MA101": {"2024-01-01": "present"}}}
    mark_present(records, "S1", "CS101", "2024-01-02")
    assert records["S1"]["CS101"] == {"2024-01-02": "present"}
    assert records["S1"]["MA101"] == {"2024-01-01": "present"}


def test_adds_date_to_existing_course():
    records = {"S1": {"CS101": {"2024-01-01": "present"}}}
    mark_present(records, "S1", "CS101", "2024-01-02")
    assert records["S1"]["CS101"] == {"2024-01-01": "present", "2024-01-02": "present"}


def test_overwrites_existing_status():
    records = {"S1": {"CS101": {"2024-01-01": "absent"}}}
    mark_present(records, "S1", "CS101", "2024-01-01")
    assert records["S1"]["CS101"]["2024-01-01"] == "present"


def test_idempotent():
    records = {}
    mark_present(records, "S1", "CS101", "d")
    mark_present(records, "S1", "CS101", "d")
    assert records == {"S1": {"CS101": {"d": "present"}}}


def test_other_students_untouched():
    records = {"S2": {"CS101": {"d": "present"}}}
    mark_present(records, "S1", "CS101", "d")
    assert records["S2"] == {"CS101": {"d": "present"}}


def test_mutates_in_place():
    records = {}
    same = records
    mark_present(records, "S1", "C", "d")
    assert same is records
    assert "S1" in same


def test_empty_string_ids_allowed():
    records = {}
    assert mark_present(records, "", "", "") is True
    assert records == {"": {"": {"": "present"}}}


def test_non_string_keys():
    records = {}
    mark_present(records, 1, 2, 3)
    assert records == {1: {2: {3: "present"}}}


def test_none_records_raises():
    with pytest.raises(TypeError):
        mark_present(None, "S1", "C", "d")


def test_unhashable_date_raises():
    with pytest.raises(TypeError):
        mark_present({}, "S1", "C", ["2024-01-01"])
