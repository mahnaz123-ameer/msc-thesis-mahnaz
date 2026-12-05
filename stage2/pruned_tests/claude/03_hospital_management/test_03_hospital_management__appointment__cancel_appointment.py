import pytest
from appointment import cancel_appointment


def make(status="scheduled"):
    return {"A1": {"patient_id": "P1", "doctor_id": "D1", "date": "2024-01-10",
                   "time_slot": "10:00", "type": "consultation", "status": status, "notes": ""}}


def test_cancel_scheduled():
    a = make()
    assert cancel_appointment(a, "A1", "sick") == (True, "Appointment cancelled")
    assert a["A1"]["status"] == "cancelled"
    assert a["A1"]["cancel_reason"] == "sick"


def test_default_reason_empty():
    a = make()
    cancel_appointment(a, "A1")
    assert a["A1"]["cancel_reason"] == ""


def test_cancel_already_cancelled_allowed():
    a = make("cancelled")
    ok, _ = cancel_appointment(a, "A1", "again")
    assert ok is True
    assert a["A1"]["cancel_reason"] == "again"


def test_cancel_completed_rejected():
    a = make("completed")
    assert cancel_appointment(a, "A1") == (False, "Cannot cancel completed appointment")
    assert a["A1"]["status"] == "completed"
    assert "cancel_reason" not in a["A1"]


def test_not_found():
    assert cancel_appointment(make(), "X") == (False, "Appointment not found")


def test_empty_appointments():
    assert cancel_appointment({}, "A1") == (False, "Appointment not found")


def test_other_fields_untouched():
    a = make()
    cancel_appointment(a, "A1", "r")
    assert a["A1"]["patient_id"] == "P1"
    assert a["A1"]["notes"] == ""


def test_only_target_cancelled():
    a = make()
    a["A2"] = dict(a["A1"])
    cancel_appointment(a, "A1")
    assert a["A2"]["status"] == "scheduled"


def test_missing_status_key_raises():
    with pytest.raises(KeyError):
        cancel_appointment({"A1": {}}, "A1")


def test_none_appointments_raises():
    with pytest.raises(TypeError):
        cancel_appointment(None, "A1")
