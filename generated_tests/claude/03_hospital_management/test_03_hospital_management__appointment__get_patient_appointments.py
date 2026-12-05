import pytest
from appointment import get_patient_appointments


def make_appointments():
    return {
        "A1": {"patient_id": "P1", "doctor_id": "D1", "status": "scheduled"},
        "A2": {"patient_id": "P2", "doctor_id": "D1", "status": "completed"},
        "A3": {"patient_id": "P1", "doctor_id": "D2", "status": "cancelled"},
    }


def test_returns_all_patient_appointments():
    result = get_patient_appointments(make_appointments(), "P1")
    assert set(result) == {"A1", "A3"}


def test_returns_single_appointment():
    appts = make_appointments()
    assert get_patient_appointments(appts, "P2") == {"A2": appts["A2"]}


def test_unknown_patient_returns_empty():
    assert get_patient_appointments(make_appointments(), "P99") == {}


def test_empty_appointments_returns_empty():
    assert get_patient_appointments({}, "P1") == {}


def test_includes_all_statuses():
    result = get_patient_appointments(make_appointments(), "P1")
    assert {a["status"] for a in result.values()} == {"scheduled", "cancelled"}


def test_values_are_same_objects():
    appts = make_appointments()
    result = get_patient_appointments(appts, "P1")
    assert result["A1"] is appts["A1"]


def test_returns_new_dict():
    appts = make_appointments()
    result = get_patient_appointments(appts, "P1")
    result.clear()
    assert len(appts) == 3


def test_patient_id_case_sensitive():
    assert get_patient_appointments(make_appointments(), "p1") == {}


def test_integer_patient_ids():
    appts = {1: {"patient_id": 5}, 2: {"patient_id": 6}}
    assert get_patient_appointments(appts, 5) == {1: {"patient_id": 5}}


def test_none_patient_id_returns_empty():
    assert get_patient_appointments(make_appointments(), None) == {}


def test_missing_patient_id_key_raises():
    with pytest.raises(KeyError):
        get_patient_appointments({"A1": {"doctor_id": "D1"}}, "P1")


def test_none_appointments_raises():
    with pytest.raises(AttributeError):
        get_patient_appointments(None, "P1")
