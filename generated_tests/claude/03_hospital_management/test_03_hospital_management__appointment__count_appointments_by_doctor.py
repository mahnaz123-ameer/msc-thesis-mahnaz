import pytest
from appointment import count_appointments_by_doctor


def make_appointments():
    return {
        "A1": {"doctor_id": "D1", "patient_id": "P1", "status": "scheduled"},
        "A2": {"doctor_id": "D1", "patient_id": "P2", "status": "completed"},
        "A3": {"doctor_id": "D2", "patient_id": "P1", "status": "cancelled"},
        "A4": {"doctor_id": "D1", "patient_id": "P3", "status": "no_show"},
    }


def test_counts_multiple_appointments_for_doctor():
    assert count_appointments_by_doctor(make_appointments(), "D1") == 3


def test_counts_single_appointment_for_doctor():
    assert count_appointments_by_doctor(make_appointments(), "D2") == 1


def test_unknown_doctor_returns_zero():
    assert count_appointments_by_doctor(make_appointments(), "D99") == 0


def test_empty_appointments_returns_zero():
    assert count_appointments_by_doctor({}, "D1") == 0


def test_counts_all_statuses():
    appts = {
        "A1": {"doctor_id": "D1", "status": "cancelled"},
        "A2": {"doctor_id": "D1", "status": "no_show"},
    }
    assert count_appointments_by_doctor(appts, "D1") == 2


def test_doctor_id_match_is_exact_and_case_sensitive():
    appts = {"A1": {"doctor_id": "d1"}, "A2": {"doctor_id": "D1 "}}
    assert count_appointments_by_doctor(appts, "D1") == 0


def test_integer_doctor_ids():
    appts = {1: {"doctor_id": 10}, 2: {"doctor_id": 10}, 3: {"doctor_id": 11}}
    assert count_appointments_by_doctor(appts, 10) == 2


def test_none_doctor_id_returns_zero():
    assert count_appointments_by_doctor(make_appointments(), None) == 0


def test_does_not_modify_input():
    appts = make_appointments()
    before = {k: dict(v) for k, v in appts.items()}
    count_appointments_by_doctor(appts, "D1")
    assert appts == before


def test_missing_doctor_id_key_raises_key_error():
    appts = {"A1": {"patient_id": "P1"}}
    with pytest.raises(KeyError):
        count_appointments_by_doctor(appts, "D1")


def test_none_appointments_raises_attribute_error():
    with pytest.raises(AttributeError):
        count_appointments_by_doctor(None, "D1")


def test_list_appointments_raises_attribute_error():
    with pytest.raises(AttributeError):
        count_appointments_by_doctor([{"doctor_id": "D1"}], "D1")
