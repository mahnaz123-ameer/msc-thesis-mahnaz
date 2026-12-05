import pytest
from appointment import complete_appointment


def make(status="scheduled"):
    return {"A1": {"patient_id": "P1", "doctor_id": "D1", "date": "2024-01-10",
                   "time_slot": "10:00", "type": "consultation", "status": status, "notes": ""}}


def test_complete_scheduled():
    a = make()
    assert complete_appointment(a, "A1", "All good") == (True, "Appointment completed")
    assert a["A1"]["status"] == "completed"
    assert a["A1"]["notes"] == "All good"


def test_default_notes_empty():
    a = make()
    a["A1"]["notes"] = "old"
    complete_appointment(a, "A1")
    assert a["A1"]["notes"] == ""


def test_complete_already_completed_overwrites_notes():
    a = make("completed")
    ok, _ = complete_appointment(a, "A1", "new")
    assert ok is True
    assert a["A1"]["notes"] == "new"


def test_cancelled_cannot_complete():
    a = make("cancelled")
    assert complete_appointment(a, "A1", "x") == (False, "Cannot complete cancelled appointment")
    assert a["A1"]["status"] == "cancelled"
    assert a["A1"]["notes"] == ""


def test_not_found():
    assert complete_appointment(make(), "X") == (False, "Appointment not found")


def test_empty_appointments():
    assert complete_appointment({}, "A1") == (False, "Appointment not found")


def test_other_appointments_untouched():
    a = make()
    a["A2"] = dict(a["A1"])
    complete_appointment(a, "A1")
    assert a["A2"]["status"] == "scheduled"


def test_missing_status_key_raises():
    with pytest.raises(KeyError):
        complete_appointment({"A1": {}}, "A1")


def test_none_appointments_raises():
    with pytest.raises(TypeError):
        complete_appointment(None, "A1")
