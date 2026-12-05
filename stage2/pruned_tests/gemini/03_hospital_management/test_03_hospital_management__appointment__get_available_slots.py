import pytest

from appointment import get_available_slots


def test_get_available_slots_filters_booked_slots():
    appointments = {
        "A1": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "09:00",
            "status": "scheduled",
        },
        "A2": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "11:00",
            "status": "confirmed",
        },
    }
    all_slots = ["09:00", "10:00", "11:00", "12:00"]

    assert get_available_slots(appointments, "D1", "2026-12-10", all_slots) == ["10:00", "12:00"]


def test_cancelled_appointments_keep_slots_available():
    appointments = {
        "A1": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "09:00",
            "status": "cancelled",
        }
    }
    all_slots = ["09:00", "10:00"]

    assert get_available_slots(appointments, "D1", "2026-12-10", all_slots) == ["09:00", "10:00"]


def test_other_doctors_and_dates_do_not_block_slots():
    appointments = {
        "A1": {
            "doctor_id": "D2",
            "date": "2026-12-10",
            "time_slot": "09:00",
            "status": "scheduled",
        },
        "A2": {
            "doctor_id": "D1",
            "date": "2026-12-11",
            "time_slot": "10:00",
            "status": "scheduled",
        },
    }
    all_slots = ["09:00", "10:00", "11:00"]

    assert get_available_slots(appointments, "D1", "2026-12-10", all_slots) == ["09:00", "10:00", "11:00"]


def test_empty_appointments_and_empty_all_slots():
    assert get_available_slots({}, "D1", "2026-12-10", ["09:00", "10:00"]) == ["09:00", "10:00"]
    assert get_available_slots({}, "D1", "2026-12-10", []) == []


def test_all_slots_booked_returns_empty_list():
    appointments = {
        "A1": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "09:00",
            "status": "scheduled",
        },
        "A2": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "10:00",
            "status": "completed",
        },
    }

    assert get_available_slots(appointments, "D1", "2026-12-10", ["09:00", "10:00"]) == []


def test_preserves_order_and_ignores_extra_booked_slots():
    appointments = {
        "A1": {
            "doctor_id": "D1",
            "date": "2026-12-10",
            "time_slot": "15:00",
            "status": "scheduled",
        }
    }
    all_slots = ["13:00", "09:00", "11:00"]

    assert get_available_slots(appointments, "D1", "2026-12-10", all_slots) == ["13:00", "09:00", "11:00"]


def test_invalid_inputs_raise_expected_exceptions():
    with pytest.raises(AttributeError):
        get_available_slots(None, "D1", "2026-12-10", ["09:00"])  # type: ignore[arg-type]

    with pytest.raises(TypeError):
        get_available_slots({}, "D1", "2026-12-10", None)  # type: ignore[arg-type]

    malformed = {"A1": {"doctor_id": "D1", "date": "2026-12-10"}}
    with pytest.raises(KeyError):
        get_available_slots(malformed, "D1", "2026-12-10", ["09:00"])
