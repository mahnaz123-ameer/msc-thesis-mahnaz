import pytest
from appointment import book_appointment


def test_book_new_appointment():
    appts = {}
    assert book_appointment(appts, "A1", "P1", "D1", "2024-01-10", "10:00") == (True, "Appointment booked")
    assert appts["A1"] == {
        "patient_id": "P1", "doctor_id": "D1",
        "date": "2024-01-10", "time_slot": "10:00", "type": "consultation",
        "status": "scheduled", "notes": "",
    }


def test_custom_appointment_type():
    appts = {}
    book_appointment(appts, "A1", "P1", "D1", "2024-01-10", "10:00", appt_type="follow-up")
    assert appts["A1"]["type"] == "follow-up"


def test_duplicate_id_rejected():
    appts = {}
    book_appointment(appts, "A1", "P1", "D1", "2024-01-10", "10:00")
    assert book_appointment(appts, "A1", "P2", "D2", "2024-01-11", "11:00") == (False, "Appointment ID already exists")
    assert appts["A1"]["patient_id"] == "P1"


def test_doctor_conflict_same_slot():
    appts = {}
    book_appointment(appts, "A1", "P1", "D1", "2024-01-10", "10:00")
    assert book_appointment(appts, "A2", "P2", "D1", "2024-01-10", "10:00") == (False, "Doctor not available at this time")
    assert "A2" not in appts


def test_same_doctor_different_time_ok():
    appts = {}
    book_appointment(appts, "A1", "P1", "D1", "2024-01-10", "10:00")
    ok, _ = book_appointment(appts, "A2", "P2", "D1", "2024-01-10", "11:00")
    assert ok is True


def test_same_doctor_different_date_ok():
    appts = {}
    book_appointment(appts, "A1", "P1", "D1", "2024-01-10", "10:00")
    ok, _ = book_appointment(appts, "A2", "P2", "D1", "2024-01-11", "10:00")
    assert ok is True


def test_different_doctor_same_slot_ok():
    appts = {}
    book_appointment(appts, "A1", "P1", "D1", "2024-01-10", "10:00")
    ok, _ = book_appointment(appts, "A2", "P2", "D2", "2024-01-10", "10:00")
    assert ok is True


def test_slot_free_after_cancellation():
    appts = {}
    book_appointment(appts, "A1", "P1", "D1", "2024-01-10", "10:00")
    appts["A1"]["status"] = "cancelled"
    ok, _ = book_appointment(appts, "A2", "P2", "D1", "2024-01-10", "10:00")
    assert ok is True


def test_duplicate_id_checked_before_conflict():
    appts = {}
    book_appointment(appts, "A1", "P1", "D1", "2024-01-10", "10:00")
    assert book_appointment(appts, "A1", "P1", "D1", "2024-01-10", "10:00")[1] == "Appointment ID already exists"


def test_multiple_bookings_stored():
    appts = {}
    for i in range(3):
        book_appointment(appts, f"A{i}", "P1", "D1", "2024-01-10", f"1{i}:00")
    assert len(appts) == 3


def test_none_appointments_raises():
    with pytest.raises(TypeError):
        book_appointment(None, "A1", "P1", "D1", "2024-01-10", "10:00")
