import pytest
from doctor import remove_doctor

def test_remove_doctor_success():
    """Test successfully removing an existing doctor."""
    doctors = {"D001": {"name": "Dr. Smith", "specialty": "Cardiology"}}
    success, message = remove_doctor(doctors, "D001")
    
    assert success is True
    assert message == "Doctor removed"
    assert "D001" not in doctors
    assert len(doctors) == 0

def test_remove_doctor_not_found():
    """Test trying to remove a doctor ID that does not exist."""
    doctors = {"D001": {"name": "Dr. Smith", "specialty": "Cardiology"}}
    success, message = remove_doctor(doctors, "D999")
    
    assert success is False
    assert message == "Doctor not found"
    assert "D001" in doctors
    assert len(doctors) == 1

def test_remove_doctor_empty_dict():
    """Test removing from an empty doctors dictionary."""
    doctors = {}
    success, message = remove_doctor(doctors, "D001")
    
    assert success is False
    assert message == "Doctor not found"
    assert len(doctors) == 0

def test_remove_doctor_none_id():
    """Test removing with None as the doctor_id when not present."""
    doctors = {"D001": {"name": "Dr. Smith", "specialty": "Cardiology"}}
    success, message = remove_doctor(doctors, None)
    
    assert success is False
    assert message == "Doctor not found"
    assert "D001" in doctors
