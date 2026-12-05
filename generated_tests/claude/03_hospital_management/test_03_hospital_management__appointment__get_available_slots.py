import copy
from datetime import date as dt_date

import pytest

from appointment import get_available_slots


# ---------- Helpers ----------

ALL_SLOTS = ["09:00", "10:00", "11:00", "12:00", "14:00", "15:00"]


def appt(doctor_id="D1", date="2026-12-10", time_slot="10:00", status="scheduled", **extra):
    record = {
        "doctor_id": doctor_id,
        "date": date,
        "time_slot": time_slot,
        "status": status,
    }
    record.update(extra)
    return record


def make_appointments():
    return {
        "A1": appt("D1", "2026-12-10", "10:00", "scheduled"),
        "A2": appt("D1", "2026-12-10", "12:00", "confirmed"),
        "A3": appt("D1", "2026-12-10", "14:00", "cancelled"),
        "A4": appt("D2", "2026-12-10", "09:00", "scheduled"),
        "A5": appt("D1", "2026-12-11", "11:00", "scheduled"),
    }


# ---------- Normal cases ----------

def test_booked_slots_are_removed():
    result = get_available_slots(make_appointments(), "D1", "2026-12-10", ALL_SLOTS)
    assert result == ["09:00", "11:00", "14:00", "15:00"]


def test_other_doctor_bookings_are_ignored():
    result = get_available_slots(make_appointments(), "D1", "2026-12-10", ALL_SLOTS)
    assert "09:00" in result


def test_other_date_bookings_are_ignored():
    result = get_available_slots(make_appointments(), "D1", "2026-12-10", ALL_SLOTS)
    assert "11:00" in result


def test_cancelled_slot_is_available():
    result = get_available_slots(make_appointments(), "D1", "2026-12-10", ALL_SLOTS)
    assert "14:00" in result


def test_second_doctor_availability():
    result = get_available_slots(make_appointments(), "D2", "2026-12-10", ALL_SLOTS)
    assert result == ["10:00", "11:00", "12:00", "14:00", "15:00"]


def test_doctor_on_other_date():
    result = get_available_slots(make_appointments(), "D1", "2026-12-11", ALL_SLOTS)
    assert result == ["09:00", "10:00", "12:00", "14:00", "15:00"]


def test_doctor_with_no_appointments_gets_all_slots():
    result = get_available_slots(make_appointments(), "D99", "2026-12-10", ALL_SLOTS)
    assert result == ALL_SLOTS


def test_returns_a_list():
    result = get_available_slots(make_appointments(), "D1", "2026-12-10", ALL_SLOTS)
    assert isinstance(result, list)


def test_order_of_all_slots_is_preserved():
    slots = ["15:00", "09:00", "11:00", "10:00"]
    result = get_available_slots(make_appointments(), "D1", "2026-12-10", slots)
    assert result == ["15:00", "09:00", "11:00"]


def test_does_not_modify_inputs():
    appointments = make_appointments()
    slots = list(ALL_SLOTS)
    appts_before = copy.deepcopy(appointments)
    get_available_slots(appointments, "D1", "2026-12-10", slots)
    assert appointments == appts_before
    assert slots == ALL_SLOTS


def test_returns_new_list_object():
    slots = list(ALL_SLOTS)
    result = get_available_slots({}, "D1", "2026-12-10", slots)
    assert result == slots
    assert result is not slots


# ---------- Status handling ----------

@pytest.mark.parametrize("status", ["scheduled", "confirmed", "completed", "pending", "no_show"])
def test_non_cancelled_statuses_block_slot(status):
    appointments = {"A1": appt(status=status)}
    result = get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS)
    assert "10:00" not in result


def test_status_match_is_case_sensitive():
    appointments = {"A1": appt(status="Cancelled")}
    result = get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS)
    assert "10:00" not in result


def test_cancelled_and_active_in_same_slot_blocks_slot():
    appointments = {
        "A1": appt(status="cancelled"),
        "A2": appt(status="scheduled"),
    }
    result = get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS)
    assert "10:00" not in result


def test_all_cancelled_frees_every_slot():
    appointments = {
        f"A{i}": appt(time_slot=s, status="cancelled") for i, s in enumerate(ALL_SLOTS)
    }
    assert get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS) == ALL_SLOTS


# ---------- Edge cases ----------

def test_empty_appointments_returns_all_slots():
    assert get_available_slots({}, "D1", "2026-12-10", ALL_SLOTS) == ALL_SLOTS


def test_empty_all_slots_returns_empty_list():
    assert get_available_slots(make_appointments(), "D1", "2026-12-10", []) == []


def test_fully_booked_returns_empty_list():
    appointments = {f"A{i}": appt(time_slot=s) for i, s in enumerate(ALL_SLOTS)}
    assert get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS) == []


def test_booked_slot_not_in_all_slots_is_ignored():
    appointments = {"A1": appt(time_slot="18:00")}
    assert get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS) == ALL_SLOTS


def test_duplicate_bookings_of_same_slot():
    appointments = {"A1": appt(), "A2": appt()}
    result = get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS)
    assert result == ["09:00", "11:00", "12:00", "14:00", "15:00"]


def test_duplicate_free_slots_in_all_slots_are_kept():
    slots = ["09:00", "09:00", "10:00"]
    result = get_available_slots(make_appointments(), "D1", "2026-12-10", slots)
    assert result == ["09:00", "09:00"]


def test_duplicate_booked_slots_in_all_slots_are_all_removed():
    slots = ["10:00", "09:00", "10:00"]
    result = get_available_slots(make_appointments(), "D1", "2026-12-10", slots)
    assert result == ["09:00"]


def test_tuple_all_slots_is_accepted():
    result = get_available_slots(make_appointments(), "D1", "2026-12-10", tuple(ALL_SLOTS))
    assert result == ["09:00", "11:00", "14:00", "15:00"]


def test_generator_all_slots_is_accepted():
    result = get_available_slots(
        make_appointments(), "D1", "2026-12-10", (s for s in ALL_SLOTS)
    )
    assert result == ["09:00", "11:00", "14:00", "15:00"]


def test_slot_match_is_exact():
    appointments = {"A1": appt(time_slot="10:00")}
    slots = ["10:00 ", "10:0", "10:00"]
    assert get_available_slots(appointments, "D1", "2026-12-10", slots) == ["10:00 ", "10:0"]


def test_doctor_id_match_is_exact():
    appointments = {"A1": appt(doctor_id="D1")}
    assert get_available_slots(appointments, "d1", "2026-12-10", ALL_SLOTS) == ALL_SLOTS


def test_doctor_id_type_must_match():
    appointments = {"A1": appt(doctor_id=101)}
    assert "10:00" not in get_available_slots(appointments, 101, "2026-12-10", ALL_SLOTS)
    assert get_available_slots(appointments, "101", "2026-12-10", ALL_SLOTS) == ALL_SLOTS


def test_date_format_must_match():
    appointments = {"A1": appt(date="2026-12-10")}
    assert get_available_slots(appointments, "D1", "10/12/2026", ALL_SLOTS) == ALL_SLOTS


def test_date_objects_are_supported():
    appointments = {"A1": appt(date=dt_date(2026, 12, 10))}
    assert "10:00" not in get_available_slots(
        appointments, "D1", dt_date(2026, 12, 10), ALL_SLOTS
    )
    assert get_available_slots(
        appointments, "D1", dt_date(2026, 12, 11), ALL_SLOTS
    ) == ALL_SLOTS


def test_integer_slots_are_supported():
    appointments = {"A1": appt(time_slot=10)}
    assert get_available_slots(appointments, "D1", "2026-12-10", [9, 10, 11]) == [9, 11]


def test_extra_fields_in_appointment_are_ignored():
    appointments = {"A1": appt(patient_id="P1", notes="x")}
    assert "10:00" not in get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS)


def test_missing_date_not_accessed_when_doctor_differs():
    appointments = {"A1": {"doctor_id": "D2", "time_slot": "10:00", "status": "scheduled"}}
    assert get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS) == ALL_SLOTS


def test_missing_status_not_accessed_when_date_differs():
    appointments = {"A1": {"doctor_id": "D1", "date": "2026-12-11", "time_slot": "10:00"}}
    assert get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS) == ALL_SLOTS


def test_none_query_values_match_nothing():
    appointments = make_appointments()
    assert get_available_slots(appointments, None, "2026-12-10", ALL_SLOTS) == ALL_SLOTS
    assert get_available_slots(appointments, "D1", None, ALL_SLOTS) == ALL_SLOTS


# ---------- Invalid inputs ----------

def test_none_appointments_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_available_slots(None, "D1", "2026-12-10", ALL_SLOTS)


def test_list_appointments_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_available_slots([appt()], "D1", "2026-12-10", ALL_SLOTS)


def test_none_all_slots_raises_type_error():
    with pytest.raises(TypeError):
        get_available_slots(make_appointments(), "D1", "2026-12-10", None)


def test_integer_all_slots_raises_type_error():
    with pytest.raises(TypeError):
        get_available_slots(make_appointments(), "D1", "2026-12-10", 5)


def test_appointment_missing_doctor_id_raises_key_error():
    appointments = {"A1": {"date": "2026-12-10", "time_slot": "10:00", "status": "scheduled"}}
    with pytest.raises(KeyError):
        get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS)


def test_appointment_missing_status_raises_key_error_when_matching():
    appointments = {"A1": {"doctor_id": "D1", "date": "2026-12-10", "time_slot": "10:00"}}
    with pytest.raises(KeyError):
        get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS)


def test_appointment_missing_time_slot_raises_key_error_when_matching():
    appointments = {"A1": {"doctor_id": "D1", "date": "2026-12-10", "status": "scheduled"}}
    with pytest.raises(KeyError):
        get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS)


def test_none_appointment_record_raises_type_error():
    with pytest.raises(TypeError):
        get_available_slots({"A1": None}, "D1", "2026-12-10", ALL_SLOTS)


def test_unhashable_booked_time_slot_raises_type_error():
    appointments = {"A1": appt(time_slot=["10:00"])}
    with pytest.raises(TypeError):
        get_available_slots(appointments, "D1", "2026-12-10", ALL_SLOTS)


def test_unhashable_entry_in_all_slots_raises_type_error():
    with pytest.raises(TypeError):
        get_available_slots({}, "D1", "2026-12-10", [["10:00"]])


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "doctor_id, date, expected",
    [
        ("D1", "2026-12-10", ["09:00", "11:00", "14:00", "15:00"]),
        ("D1", "2026-12-11", ["09:00", "10:00", "12:00", "14:00", "15:00"]),
        ("D2", "2026-12-10", ["10:00", "11:00", "12:00", "14:00", "15:00"]),
        ("D2", "2026-12-11", ALL_SLOTS),
        ("D3", "2026-12-10", ALL_SLOTS),
    ],
)
def test_availability_table(doctor_id, date, expected):
    assert get_available_slots(make_appointments(), doctor_id, date, ALL_SLOTS) == expected
