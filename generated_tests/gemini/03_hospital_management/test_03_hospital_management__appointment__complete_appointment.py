import pytest
from appointment import complete_appointment


def test_complete_appointment_success_default_notes():
    appointments = {
        "1": {"status": "scheduled", "notes": ""}
    }
    success, message = complete_appointment(appointments, "1")
    assert success is True
    assert message == "Appointment completed"
    assert appointments["1"]["status"] == "completed"
    assert appointments["1"]["notes"] == ""


def test_complete_appointment_success_with_notes():
    appointments = {
        "101": {"status": "confirmed", "notes": "initial note"}
    }
    success, message = complete_appointment(appointments, "101", notes="Patient is healthy.")
    assert success is True
    assert message == "Appointment completed"
    assert appointments["101"]["status"] == "completed"
    assert appointments["101"]["notes"] == "Patient is healthy."


def test_complete_appointment_not_found():
    appointments = {
        "1": {"status": "scheduled", "notes": ""}
    }
    success, message = complete_appointment(appointments, "999")
    assert success is False
    assert message == "Appointment not found"


def test_complete_appointment_already_cancelled():
    appointments = {
        "2": {"status": "cancelled", "notes": "Doctor unavailable"}
    }
    success, message = complete_appointment(appointments, "2", notes="Trying to complete")
    assert success is False
    assert message == "Cannot complete cancelled appointment"
    # Ensure status and notes were not modified
    assert appointments["2"]["status"] == "cancelled"
    assert appointments["2"]["notes"] == "Doctor unavailable"


def test_complete_appointment_already_completed():
    appointments = {
        "3": {"status": "completed", "notes": "Done previously"}
    }
    success, message = complete_appointment(appointments, "3", notes="Updating notes")
    assert success is True
    assert message == "Appointment completed"
    assert appointments["3"]["status"] == "completed"
    assert appointments["3"]["notes"] == "Updating notes"


def test_complete_appointment_empty_dictionary():
    appointments = {}
    success, message = complete_appointment(appointments, "1")
    assert success is False
    assert message == "Appointment not found"
