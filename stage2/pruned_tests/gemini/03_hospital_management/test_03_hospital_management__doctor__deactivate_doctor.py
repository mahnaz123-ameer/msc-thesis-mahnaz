import pytest
from doctor import deactivate_doctor

def test_deactivate_existing_doctor():
    """Test deactivating an existing active doctor."""
    doctors = {
        "D001": {"name": "Dr. Smith", "active": True}
    }
    success, message = deactivate_doctor(doctors, "D001")
    
    assert success is True
    assert message == "Doctor deactivated"
    assert doctors["D001"]["active"] is False

def test_deactivate_already_inactive_doctor():
    """Test deactivating a doctor who is already inactive."""
    doctors = {
        "D002": {"name": "Dr. Jones", "active": False}
    }
    success, message = deactivate_doctor(doctors, "D002")
    
    assert success is True
    assert message == "Doctor deactivated"
    assert doctors["D002"]["active"] is False

def test_deactivate_nonexistent_doctor():
    """Test attempting to deactivate a doctor ID that does not exist."""
    doctors = {
        "D001": {"name": "Dr. Smith", "active": True}
    }
    success, message = deactivate_doctor(doctors, "D999")
    
    assert success is False
    assert message == "Doctor not found"

def test_deactivate_empty_doctors_dict():
    """Test deactivation when the doctors dictionary is empty."""
    doctors = {}
    success, message = deactivate_doctor(doctors, "D001")
    
    assert success is False
    assert message == "Doctor not found"

def test_deactivate_with_none_doctor_id():
    """Test deactivation with None as the doctor_id."""
    doctors = {
        "D001": {"name": "Dr. Smith", "active": True}
    }
    success, message = deactivate_doctor(doctors, None)
    
    assert success is False
    assert message == "Doctor not found"
