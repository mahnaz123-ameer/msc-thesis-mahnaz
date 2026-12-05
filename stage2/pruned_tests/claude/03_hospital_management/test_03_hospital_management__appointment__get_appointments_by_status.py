import pytest
from appointment import get_appointments_by_status


def make_appointments():
    return {
        "A1": {"doctor_id": "D1", "status": "scheduled"},
        "A2": {"doctor_id": "D2", "status": "completed"},
        "A3": {"doctor_id": "D1", "status": "scheduled"},
        "A4": {"doctor_id": "D3", "status": "cancelled"},
    }


def test_returns_matching_scheduled_appointments():
    result = get_appointments_by_status(make_appointments(), "scheduled")
    assert set(result.keys()) == {"A1", "A3"}


def test_returns_single_match():
    result = get_appointments_by_status(make_appointments(), "completed")
    assert result == {"A2": {"doctor_id": "D2", "status": "completed"}}


def test_no_match_returns_empty_dict():
    assert get_appointments_by_status(make_appointments(), "no_show") == {}


def test_empty_input_returns_empty_dict():
    assert get_appointments_by_status({}, "scheduled") == {}


def test_returns_dict_type():
    assert isinstance(get_appointments_by_status(make_appointments(), "scheduled"), dict)


def test_result_values_are_same_objects():
    appts = make_appointments()
    result = get_appointments_by_status(appts, "cancelled")
    assert result["A4"] is appts["A4"]


def test_result_is_new_dict_not_input():
    appts = make_appointments()
    result = get_appointments_by_status(appts, "scheduled")
    assert result is not appts
    result.clear()
    assert len(appts) == 4


def test_status_is_case_sensitive():
    assert get_appointments_by_status(make_appointments(), "Scheduled") == {}


def test_empty_status_string():
    appts = {"A1": {"status": ""}, "A2": {"status": "scheduled"}}
    assert get_appointments_by_status(appts, "") == {"A1": {"status": ""}}


def test_none_status_returns_empty():
    assert get_appointments_by_status(make_appointments(), None) == {}


def test_missing_status_key_raises():
    with pytest.raises(KeyError):
        get_appointments_by_status({"A1": {"doctor_id": "D1"}}, "scheduled")


def test_none_appointments_raises():
    with pytest.raises(AttributeError):
        get_appointments_by_status(None, "scheduled")
