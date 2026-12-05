import pytest
from appointment import get_todays_appointments


def make_appointments():
    return {
        "A1": {"date": "2024-06-10", "status": "scheduled"},
        "A2": {"date": "2024-06-11", "status": "scheduled"},
        "A3": {"date": "2024-06-10", "status": "cancelled"},
        "A4": {"date": "2024-06-09", "status": "completed"},
    }


def test_returns_appointments_for_today():
    result = get_todays_appointments(make_appointments(), "2024-06-10")
    assert set(result) == {"A1", "A3"}


def test_includes_any_status():
    result = get_todays_appointments(make_appointments(), "2024-06-10")
    assert result["A3"]["status"] == "cancelled"


def test_single_match():
    result = get_todays_appointments(make_appointments(), "2024-06-09")
    assert set(result) == {"A4"}


def test_no_appointments_today():
    assert get_todays_appointments(make_appointments(), "2025-01-01") == {}


def test_empty_appointments():
    assert get_todays_appointments({}, "2024-06-10") == {}


def test_date_format_must_match_exactly():
    assert get_todays_appointments(make_appointments(), "10-06-2024") == {}


def test_works_with_date_objects():
    import datetime
    d = datetime.date(2024, 6, 10)
    appts = {"A1": {"date": d}, "A2": {"date": datetime.date(2024, 6, 11)}}
    assert set(get_todays_appointments(appts, d)) == {"A1"}


def test_string_vs_date_object_do_not_match():
    import datetime
    appts = {"A1": {"date": "2024-06-10"}}
    assert get_todays_appointments(appts, datetime.date(2024, 6, 10)) == {}


def test_values_are_same_objects():
    appts = make_appointments()
    result = get_todays_appointments(appts, "2024-06-10")
    assert result["A1"] is appts["A1"]


def test_none_today_returns_empty():
    assert get_todays_appointments(make_appointments(), None) == {}


def test_missing_date_key_raises():
    with pytest.raises(KeyError):
        get_todays_appointments({"A1": {"status": "scheduled"}}, "2024-06-10")


def test_none_appointments_raises():
    with pytest.raises(AttributeError):
        get_todays_appointments(None, "2024-06-10")
