import copy

import pytest

from appointment import check_doctor_conflict


# ---------- Helpers ----------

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
        "A2": appt("D1", "2026-12-10", "11:00", "scheduled"),
        "A3": appt("D2", "2026-12-10", "10:00", "scheduled"),
        "A4": appt("D1", "2026-12-11", "10:00", "cancelled"),
    }


# ---------- Normal cases ----------

def test_conflict_when_same_doctor_date_and_slot():
    assert check_doctor_conflict(make_appointments(), "D1", "2026-12-10", "10:00") is True


def test_no_conflict_for_free_time_slot():
    assert check_doctor_conflict(make_appointments(), "D1", "2026-12-10", "12:00") is False


def test_no_conflict_for_different_date():
    assert check_doctor_conflict(make_appointments(), "D1", "2026-12-12", "10:00") is False


def test_no_conflict_for_different_doctor():
    assert check_doctor_conflict(make_appointments(), "D3", "2026-12-10", "10:00") is False


def test_conflict_for_second_doctor_slot():
    assert check_doctor_conflict(make_appointments(), "D2", "2026-12-10", "10:00") is True


def test_conflict_found_in_later_entry():
    appointments = {
        "A1": appt("D9", "2026-12-10", "09:00"),
        "A2": appt("D9", "2026-12-10", "09:30"),
        "A3": appt("D1", "2026-12-10", "10:00"),
    }
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is True


def test_returns_bool_type():
    assert isinstance(check_doctor_conflict(make_appointments(), "D1", "2026-12-10", "10:00"), bool)
    assert isinstance(check_doctor_conflict(make_appointments(), "D1", "2026-12-10", "23:00"), bool)


def test_does_not_modify_appointments():
    appointments = make_appointments()
    before = copy.deepcopy(appointments)
    check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00", exclude_id="A1")
    assert appointments == before


# ---------- Status handling ----------

def test_cancelled_appointment_does_not_conflict():
    assert check_doctor_conflict(make_appointments(), "D1", "2026-12-11", "10:00") is False


@pytest.mark.parametrize("status", ["scheduled", "confirmed", "completed", "pending", "no_show"])
def test_non_cancelled_statuses_conflict(status):
    appointments = {"A1": appt(status=status)}
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is True


def test_status_match_is_case_sensitive():
    appointments = {"A1": appt(status="Cancelled")}
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is True


def test_cancelled_and_active_in_same_slot_conflicts():
    appointments = {
        "A1": appt(status="cancelled"),
        "A2": appt(status="scheduled"),
    }
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is True


def test_only_cancelled_in_slot_does_not_conflict():
    appointments = {
        "A1": appt(status="cancelled"),
        "A2": appt(status="cancelled"),
    }
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is False


# ---------- exclude_id handling ----------

def test_excluding_the_only_conflicting_appointment_returns_false():
    assert check_doctor_conflict(
        make_appointments(), "D1", "2026-12-10", "10:00", exclude_id="A1"
    ) is False


def test_excluding_unrelated_appointment_still_conflicts():
    assert check_doctor_conflict(
        make_appointments(), "D1", "2026-12-10", "10:00", exclude_id="A2"
    ) is True


def test_excluding_nonexistent_id_still_conflicts():
    assert check_doctor_conflict(
        make_appointments(), "D1", "2026-12-10", "10:00", exclude_id="NOPE"
    ) is True


def test_exclude_only_skips_one_of_two_conflicts():
    appointments = {
        "A1": appt(),
        "A2": appt(),
    }
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00", exclude_id="A1") is True


def test_exclude_id_passed_positionally():
    assert check_doctor_conflict(make_appointments(), "D1", "2026-12-10", "10:00", "A1") is False


def test_default_exclude_none_does_not_skip_normal_ids():
    appointments = {"A1": appt()}
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is True


def test_appointment_with_none_key_skipped_by_default_exclude():
    appointments = {None: appt()}
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is False


def test_integer_ids_with_exclude():
    appointments = {1: appt(), 2: appt(time_slot="11:00")}
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00", exclude_id=1) is False
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00", exclude_id="1") is True


# ---------- Edge cases: matching rules ----------

def test_empty_appointments_returns_false():
    assert check_doctor_conflict({}, "D1", "2026-12-10", "10:00") is False


def test_doctor_id_match_is_exact():
    appointments = {"A1": appt(doctor_id="D1")}
    assert check_doctor_conflict(appointments, "d1", "2026-12-10", "10:00") is False
    assert check_doctor_conflict(appointments, "D10", "2026-12-10", "10:00") is False


def test_doctor_id_type_must_match():
    appointments = {"A1": appt(doctor_id=101)}
    assert check_doctor_conflict(appointments, 101, "2026-12-10", "10:00") is True
    assert check_doctor_conflict(appointments, "101", "2026-12-10", "10:00") is False


def test_time_slot_match_is_exact_string():
    appointments = {"A1": appt(time_slot="10:00")}
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00 ") is False
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:0") is False


def test_date_format_must_match():
    appointments = {"A1": appt(date="2026-12-10")}
    assert check_doctor_conflict(appointments, "D1", "10/12/2026", "10:00") is False


def test_date_objects_are_supported():
    from datetime import date as dt_date
    appointments = {"A1": appt(date=dt_date(2026, 12, 10))}
    assert check_doctor_conflict(appointments, "D1", dt_date(2026, 12, 10), "10:00") is True
    assert check_doctor_conflict(appointments, "D1", dt_date(2026, 12, 11), "10:00") is False


def test_extra_fields_in_appointment_are_ignored():
    appointments = {"A1": appt(patient_id="P1", notes="follow-up")}
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is True


def test_missing_status_not_accessed_when_doctor_differs():
    appointments = {"A1": {"doctor_id": "D2", "date": "2026-12-10", "time_slot": "10:00"}}
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00") is False


# ---------- Invalid inputs ----------

def test_none_appointments_raises_attribute_error():
    with pytest.raises(AttributeError):
        check_doctor_conflict(None, "D1", "2026-12-10", "10:00")


def test_list_appointments_raises_attribute_error():
    with pytest.raises(AttributeError):
        check_doctor_conflict([appt()], "D1", "2026-12-10", "10:00")


def test_appointment_missing_doctor_id_raises_key_error():
    appointments = {"A1": {"date": "2026-12-10", "time_slot": "10:00", "status": "scheduled"}}
    with pytest.raises(KeyError):
        check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00")


def test_appointment_missing_date_raises_key_error_when_doctor_matches():
    appointments = {"A1": {"doctor_id": "D1", "time_slot": "10:00", "status": "scheduled"}}
    with pytest.raises(KeyError):
        check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00")


def test_appointment_missing_status_raises_key_error_when_slot_matches():
    appointments = {"A1": {"doctor_id": "D1", "date": "2026-12-10", "time_slot": "10:00"}}
    with pytest.raises(KeyError):
        check_doctor_conflict(appointments, "D1", "2026-12-10", "10:00")


def test_none_appointment_record_raises_type_error():
    with pytest.raises(TypeError):
        check_doctor_conflict({"A1": None}, "D1", "2026-12-10", "10:00")


def test_none_query_values_do_not_match_real_appointments():
    appointments = make_appointments()
    assert check_doctor_conflict(appointments, None, "2026-12-10", "10:00") is False
    assert check_doctor_conflict(appointments, "D1", None, "10:00") is False
    assert check_doctor_conflict(appointments, "D1", "2026-12-10", None) is False


# ---------- Parametrized table ----------

@pytest.mark.parametrize(
    "doctor_id, date, time_slot, exclude_id, expected",
    [
        ("D1", "2026-12-10", "10:00", None, True),
        ("D1", "2026-12-10", "11:00", None, True),
        ("D1", "2026-12-10", "11:00", "A2", False),
        ("D2", "2026-12-10", "10:00", None, True),
        ("D2", "2026-12-10", "10:00", "A3", False),
        ("D2", "2026-12-10", "11:00", None, False),
        ("D1", "2026-12-11", "10:00", None, False),
        ("D1", "2026-12-09", "10:00", None, False),
    ],
)
def test_conflict_table(doctor_id, date, time_slot, exclude_id, expected):
    assert check_doctor_conflict(
        make_appointments(), doctor_id, date, time_slot, exclude_id
    ) is expected
