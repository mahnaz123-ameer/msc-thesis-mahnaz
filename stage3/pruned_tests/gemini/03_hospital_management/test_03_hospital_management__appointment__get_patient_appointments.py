import pytest
from appointment import get_patient_appointments


def test_normal_case():
    """Test retrieving appointments for a patient who has multiple appointments."""
    appointments = {
        "a1": {"patient_id": "p1", "doctor_id": "d1", "time": "10:00"},
        "a2": {"patient_id": "p2", "doctor_id": "d2", "time": "11:00"},
        "a3": {"patient_id": "p1", "doctor_id": "d3", "time": "14:00"},
    }
    
    result = get_patient_appointments(appointments, "p1")
    
    expected = {
        "a1": {"patient_id": "p1", "doctor_id": "d1", "time": "10:00"},
        "a3": {"patient_id": "p1", "doctor_id": "d3", "time": "14:00"},
    }
    
    assert result == expected


def test_patient_with_single_appointment():
    """Test retrieving appointments when the patient has exactly one appointment."""
    appointments = {
        "a1": {"patient_id": "p1", "doctor_id": "d1", "time": "10:00"},
        "a2": {"patient_id": "p2", "doctor_id": "d2", "time": "11:00"},
    }
    
    result = get_patient_appointments(appointments, "p2")
    
    expected = {
        "a2": {"patient_id": "p2", "doctor_id": "d2", "time": "11:00"},
    }
    
    assert result == expected


def test_patient_with_no_appointments():
    """Test retrieving appointments for a patient ID that does not exist in the appointments."""
    appointments = {
        "a1": {"patient_id": "p1", "doctor_id": "d1", "time": "10:00"},
        "a2": {"patient_id": "p2", "doctor_id": "d2", "time": "11:00"},
    }
    
    result = get_patient_appointments(appointments, "p999")
    
    assert result == {}


def test_empty_appointments_dictionary():
    """Test retrieving appointments from an empty appointments dictionary."""
    appointments = {}
    
    result = get_patient_appointments(appointments, "p1")
    
    assert result == {}


def test_invalid_appointment_structure_missing_key():
    """Test that KeyError is raised if an appointment dictionary lacks the 'patient_id' key."""
    appointments = {
        "a1": {"doctor_id": "d1", "time": "10:00"},  # Missing 'patient_id'
    }
    
    with pytest.raises(KeyError):
        get_patient_appointments(appointments, "p1")


def test_none_patient_id():
    """Test handling of None as a patient_id."""
    appointments = {
        "a1": {"patient_id": None, "doctor_id": "d1", "time": "10:00"},
        "a2": {"patient_id": "p1", "doctor_id": "d2", "time": "11:00"},
    }
    
    result = get_patient_appointments(appointments, None)
    
    expected = {
        "a1": {"patient_id": None, "doctor_id": "d1", "time": "10:00"},
    }
    
    assert result == expected
