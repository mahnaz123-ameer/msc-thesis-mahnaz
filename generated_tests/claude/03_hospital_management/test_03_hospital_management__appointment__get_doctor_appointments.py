import pytest
from appointment import get_doctor_appointments


def make_appointments():
    return {
        "A1": {"doctor_id": "D1", "date": "2024-05-01", "status": "scheduled"},
        "A2": {"doctor_id": "D1", "date": "2024-05-02", "status": "scheduled"},
        "A3": {"doctor_id": "D2", "date": "2024-05-01", "status": "scheduled"},
        "A4": {"doctor_id": "D1", "date": "2024-05-01", "status": "completed"},
    }


def test_returns_all_appointments_for_doctor_without_date():
    result = get_doctor_appointments(make_appointments(), "D1")
    assert set(result) == {"A1", "A2", "A4"}


def test_filters_by_date():
    result = get_doctor_appointments(make_appointments(), "D1", "2024-05-01")
    assert set(result) == {"A1", "A4"}


def test_filters_by_date_keyword_argument():
    result = get_doctor_appointments(make_appointments(), "D1", date="2024-05-02")
    assert set(result) == {"A2"}


def test_date_with_no_matches_returns_empty():
    assert get_doctor_appointments(make_appointments(), "D1", "2030-01-01") == {}


def test_unknown_doctor_returns_empty():
    assert get_doctor_appointments(make_appointments(), "D99") == {}


def test_empty_appointments_returns_empty():
    assert get_doctor_appointments({}, "D1") == {}
    assert get_doctor_appointments({}, "D1", "2024-05-01") == {}


def test_empty_string_date_means_no_date_filter():
    result = get_doctor_appointments(make_appointments(), "D1", "")
    assert set(result) == {"A1", "A2", "A4"}


def test_none_date_means_no_date_filter():
    result = get_doctor_appointments(make_appointments(), "D1", None)
    assert len(result) == 3


def test_returns_same_value_objects():
    appts = make_appointments()
    result = get_doctor_appointments(appts, "D2")
    assert result["A3"] is appts["A3"]


def test_does_not_modify_input():
    appts = make_appointments()
    get_doctor_appointments(appts, "D1", "2024-05-01")
    assert len(appts) == 4


def test_date_filter_does_not_include_other_doctors():
    result = get_doctor_appointments(make_appointments(), "D2", "2024-05-01")
    assert set(result) == {"A3"}


def test_missing_doctor_id_key_raises():
    with pytest.raises(KeyError):
        get_doctor_appointments({"A1": {"date": "2024-05-01"}}, "D1")


def test_missing_date_key_raises_when_date_given():
    with pytest.raises(KeyError):
        get_doctor_appointments({"A1": {"doctor_id": "D1"}}, "D1", "2024-05-01")


def test_missing_date_key_ok_without_date():
    result = get_doctor_appointments({"A1": {"doctor_id": "D1"}}, "D1")
    assert result == {"A1": {"doctor_id": "D1"}}


def test_none_appointments_raises():
    with pytest.raises(AttributeError):
        get_doctor_appointments(None, "D1")
