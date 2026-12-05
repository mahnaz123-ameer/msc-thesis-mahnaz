import pytest
from appointment import get_upcoming_appointments


def make_appointments():
    return {
        "A1": {"date": "2024-06-10", "status": "scheduled"},
        "A2": {"date": "2024-06-15", "status": "scheduled"},
        "A3": {"date": "2024-06-05", "status": "scheduled"},
        "A4": {"date": "2024-06-20", "status": "cancelled"},
        "A5": {"date": "2024-06-20", "status": "rescheduled"},
        "A6": {"date": "2024-06-12", "status": "completed"},
    }


def test_returns_scheduled_from_today_onwards():
    result = get_upcoming_appointments(make_appointments(), "2024-06-10")
    assert set(result) == {"A1", "A2"}


def test_includes_appointment_on_today():
    result = get_upcoming_appointments(make_appointments(), "2024-06-10")
    assert "A1" in result


def test_excludes_past_appointments():
    result = get_upcoming_appointments(make_appointments(), "2024-06-10")
    assert "A3" not in result


def test_excludes_non_scheduled_statuses():
    result = get_upcoming_appointments(make_appointments(), "2024-06-01")
    assert set(result) == {"A1", "A2", "A3"}


def test_all_in_past_returns_empty():
    assert get_upcoming_appointments(make_appointments(), "2025-01-01") == {}


def test_empty_appointments():
    assert get_upcoming_appointments({}, "2024-06-10") == {}


def test_works_with_date_objects():
    import datetime
    appts = {
        "A1": {"date": datetime.date(2024, 6, 9), "status": "scheduled"},
        "A2": {"date": datetime.date(2024, 6, 11), "status": "scheduled"},
    }
    assert set(get_upcoming_appointments(appts, datetime.date(2024, 6, 10))) == {"A2"}


def test_values_are_same_objects():
    appts = make_appointments()
    result = get_upcoming_appointments(appts, "2024-06-10")
    assert result["A2"] is appts["A2"]


def test_does_not_modify_input():
    appts = make_appointments()
    get_upcoming_appointments(appts, "2024-06-10")
    assert len(appts) == 6


def test_missing_status_key_raises():
    with pytest.raises(KeyError):
        get_upcoming_appointments({"A1": {"date": "2024-06-10"}}, "2024-06-10")


def test_missing_date_key_raises_for_scheduled():
    with pytest.raises(KeyError):
        get_upcoming_appointments({"A1": {"status": "scheduled"}}, "2024-06-10")


def test_incomparable_today_type_raises():
    with pytest.raises(TypeError):
        get_upcoming_appointments({"A1": {"date": "2024-06-10", "status": "scheduled"}}, 20240610)


def test_none_appointments_raises():
    with pytest.raises(AttributeError):
        get_upcoming_appointments(None, "2024-06-10")
