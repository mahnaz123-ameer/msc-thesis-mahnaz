import pytest
from appointment import reschedule_appointment


def make_appointments():
    return {
        "A1": {"patient_id": "P1", "doctor_id": "D1", "date": "2024-06-10",
               "time_slot": "09:00", "status": "scheduled"},
        "A2": {"patient_id": "P2", "doctor_id": "D1", "date": "2024-06-11",
               "time_slot": "10:00", "status": "scheduled"},
        "A3": {"patient_id": "P3", "doctor_id": "D2", "date": "2024-06-12",
               "time_slot": "11:00", "status": "completed"},
        "A4": {"patient_id": "P4", "doctor_id": "D2", "date": "2024-06-13",
               "time_slot": "12:00", "status": "cancelled"},
    }


def test_successful_reschedule():
    appts = make_appointments()
    assert reschedule_appointment(appts, "A1", "2024-06-20", "14:00") == (True, "Appointment rescheduled")
    assert appts["A1"]["date"] == "2024-06-20"
    assert appts["A1"]["time_slot"] == "14:00"
    assert appts["A1"]["status"] == "rescheduled"


def test_reschedule_keeps_other_fields():
    appts = make_appointments()
    reschedule_appointment(appts, "A1", "2024-06-20", "14:00")
    assert appts["A1"]["patient_id"] == "P1"
    assert appts["A1"]["doctor_id"] == "D1"


def test_reschedule_to_same_slot_is_not_conflict_with_itself():
    appts = make_appointments()
    ok, msg = reschedule_appointment(appts, "A1", "2024-06-10", "09:00")
    assert ok is True
    assert msg == "Appointment rescheduled"


def test_conflict_with_other_appointment_of_same_doctor():
    appts = make_appointments()
    result = reschedule_appointment(appts, "A1", "2024-06-11", "10:00")
    assert result == (False, "Doctor not available at new time")
    assert appts["A1"]["date"] == "2024-06-10"
    assert appts["A1"]["time_slot"] == "09:00"
    assert appts["A1"]["status"] == "scheduled"


def test_same_slot_different_doctor_is_not_conflict():
    appts = make_appointments()
    ok, _ = reschedule_appointment(appts, "A1", "2024-06-12", "11:00")
    assert ok is True


def test_completed_appointment_cannot_be_rescheduled():
    appts = make_appointments()
    result = reschedule_appointment(appts, "A3", "2024-06-20", "14:00")
    assert result == (False, "Cannot reschedule completed appointment")
    assert appts["A3"]["date"] == "2024-06-12"
    assert appts["A3"]["status"] == "completed"


def test_unknown_appointment():
    appts = make_appointments()
    assert reschedule_appointment(appts, "A99", "2024-06-20", "14:00") == (False, "Appointment not found")


def test_empty_appointments():
    assert reschedule_appointment({}, "A1", "2024-06-20", "14:00") == (False, "Appointment not found")


def test_reschedule_twice():
    appts = make_appointments()
    assert reschedule_appointment(appts, "A1", "2024-06-20", "14:00")[0] is True
    assert reschedule_appointment(appts, "A1", "2024-06-21", "15:00")[0] is True
    assert appts["A1"]["date"] == "2024-06-21"
    assert appts["A1"]["status"] == "rescheduled"


def test_rescheduled_slot_then_blocks_other():
    appts = make_appointments()
    reschedule_appointment(appts, "A1", "2024-06-20", "14:00")
    result = reschedule_appointment(appts, "A2", "2024-06-20", "14:00")
    assert result == (False, "Doctor not available at new time")


def test_other_appointments_untouched():
    appts = make_appointments()
    reschedule_appointment(appts, "A1", "2024-06-20", "14:00")
    assert appts["A2"]["date"] == "2024-06-11"
    assert appts["A2"]["status"] == "scheduled"


def test_none_appointments_raises():
    with pytest.raises(TypeError):
        reschedule_appointment(None, "A1", "2024-06-20", "14:00")
