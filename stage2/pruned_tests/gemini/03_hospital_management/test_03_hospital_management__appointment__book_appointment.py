import pytest
from appointment import book_appointment

def test_book_appointment_success(monkeypatch, appointments={}):
    """Test successfully booking a new appointment with default type."""
    appointments = {}
    
    # Mock check_doctor_conflict to return False (no conflict)
    monkeypatch.setattr("appointment.check_doctor_conflict", lambda apps, doc_id, dt, ts: False)
    
    success, message = book_appointment(appointments, "A1", "P1", "D1", "2023-10-01", "10:00")
    
    assert success is True
    assert message == "Appointment booked"
    assert "A1" in appointments
    assert appointments["A1"] == {
        "patient_id": "P1",
        "doctor_id": "D1",
        "date": "2023-10-01",
        "time_slot": "10:00",
        "type": "consultation",
        "status": "scheduled",
        "notes": "",
    }

def test_book_appointment_success_custom_type(monkeypatch):
    """Test successfully booking an appointment with a custom appointment type."""
    appointments = {}
    
    monkeypatch.setattr("appointment.check_doctor_conflict", lambda apps, doc_id, dt, ts: False)
    
    success, message = book_appointment(
        appointments, "A2", "P2", "D2", "2023-10-02", "14:00", appt_type="surgery"
    )
    
    assert success is True
    assert message == "Appointment booked"
    assert appointments["A2"]["type"] == "surgery"

def test_book_appointment_duplicate_id(monkeypatch):
    """Test booking an appointment with an ID that already exists."""
    appointments = {
        "A1": {
            "patient_id": "P1", "doctor_id": "D1",
            "date": "2023-10-01", "time_slot": "10:00", "type": "consultation",
            "status": "scheduled", "notes": "",
        }
    }
    
    # Even if check_doctor_conflict returns False, duplicate ID should fail first
    monkeypatch.setattr("appointment.check_doctor_conflict", lambda apps, doc_id, dt, ts: False)
    
    success, message = book_appointment(appointments, "A1", "P2", "D2", "2023-10-01", "11:00")
    
    assert success is False
    assert message == "Appointment ID already exists"

def test_book_appointment_doctor_conflict(monkeypatch):
    """Test booking an appointment when the doctor already has a conflict at that time."""
    appointments = {}
    
    # Mock check_doctor_conflict to return True (conflict exists)
    monkeypatch.setattr("appointment.check_doctor_conflict", lambda apps, doc_id, dt, ts: True)
    
    success, message = book_appointment(appointments, "A3", "P1", "D1", "2023-10-01", "10:00")
    
    assert success is False
    assert message == "Doctor not available at this time"
    assert "A3" not in appointments
