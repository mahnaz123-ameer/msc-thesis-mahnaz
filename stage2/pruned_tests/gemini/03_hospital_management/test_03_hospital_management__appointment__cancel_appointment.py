import pytest
from appointment import cancel_appointment

def test_cancel_appointment_success_default_reason():
    appointments = {
        "A001": {"status": "scheduled", "patient": "John Doe"}
    }
    success, message = cancel_appointment(appointments, "A001")
    
    assert success is True
    assert message == "Appointment cancelled"
    assert appointments["A001"]["status"] == "cancelled"
    assert appointments["A001"]["cancel_reason"] == ""

def test_cancel_appointment_success_with_reason():
    appointments = {
        "A002": {"status": "confirmed", "patient": "Jane Doe"}
    }
    success, message = cancel_appointment(appointments, "A002", reason="Patient requested rescheduling")
    
    assert success is True
    assert message == "Appointment cancelled"
    assert appointments["A002"]["status"] == "cancelled"
    assert appointments["A002"]["cancel_reason"] == "Patient requested rescheduling"

def test_cancel_appointment_not_found():
    appointments = {
        "A001": {"status": "scheduled", "patient": "John Doe"}
    }
    success, message = cancel_appointment(appointments, "A999")
    
    assert success is False
    assert message == "Appointment not found"

def test_cancel_appointment_already_completed():
    appointments = {
        "A003": {"status": "completed", "patient": "Bob Smith"}
    }
    success, message = cancel_appointment(appointments, "A003", reason="Doctor unavailable")
    
    assert success is False
    assert message == "Cannot cancel completed appointment"
    # Ensure the status and reason were not modified
    assert appointments["A003"]["status"] == "completed"
    assert "cancel_reason" not in appointments["A003"]

def test_cancel_appointment_empty_dictionary():
    appointments = {}
    success, message = cancel_appointment(appointments, "A001")
    
    assert success is False
    assert message == "Appointment not found"
