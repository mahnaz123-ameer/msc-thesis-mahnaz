from appointment import add_appointment_notes
import pytest


def test_add_appointment_notes_success():
    """Test successfully adding notes to an existing appointment."""
    appointments = {
        "appt_001": {"patient": "John Doe", "doctor": "Dr. Smith"}
    }
    
    success, message = add_appointment_notes(appointments, "appt_001", "Patient reported mild headache.")
    
    assert success is True
    assert message == "Notes added"
    assert appointments["appt_001"]["notes"] == "Patient reported mild headache."


def test_add_appointment_notes_overwrite():
    """Test overwriting existing notes on an appointment."""
    appointments = {
        "appt_001": {"patient": "John Doe", "notes": "Initial notes"}
    }
    
    success, message = add_appointment_notes(appointments, "appt_001", "Updated clinical notes.")
    
    assert success is True
    assert message == "Notes added"
    assert appointments["appt_001"]["notes"] == "Updated clinical notes."


def test_add_appointment_notes_not_found():
    """Test attempting to add notes to a non-existent appointment ID."""
    appointments = {
        "appt_001": {"patient": "John Doe"}
    }
    
    success, message = add_appointment_notes(appointments, "appt_999", "Some notes")
    
    assert success is False
    assert message == "Appointment not found"
    assert "appt_999" not in appointments


def test_add_appointment_notes_empty_dictionary():
    """Test attempting to add notes when the appointments dictionary is empty."""
    appointments = {}
    
    success, message = add_appointment_notes(appointments, "appt_001", "Notes")
    
    assert success is False
    assert message == "Appointment not found"
    assert appointments == {}


def test_add_appointment_notes_empty_string_notes():
    """Test adding an empty string as notes."""
    appointments = {
        "appt_001": {"patient": "John Doe", "notes": "Old notes"}
    }
    
    success, message = add_appointment_notes(appointments, "appt_001", "")
    
    assert success is True
    assert message == "Notes added"
    assert appointments["appt_001"]["notes"] == ""
