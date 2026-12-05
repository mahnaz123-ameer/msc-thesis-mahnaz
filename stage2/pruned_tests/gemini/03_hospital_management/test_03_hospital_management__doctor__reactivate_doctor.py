import pytest
from doctor import reactivate_doctor


def test_reactivate_doctor_success():
    """Test successfully reactivating an inactive doctor."""
    doctors = {
        "D001": {"name": "Dr. Smith", "active": False}
    }
    success, message = reactivate_doctor(doctors, "D001")
    
    assert success is True
    assert message == "Doctor reactivated"
    assert doctors["D001"]["active"] is True


def test_reactivate_doctor_already_active():
    """Test reactivating a doctor who is already active."""
    doctors = {
        "D002": {"name": "Dr. Jones", "active": True}
    }
    success, message = reactivate_doctor(doctors, "D002")
    
    assert success is True
    assert message == "Doctor reactivated"
    assert doctors["D002"]["active"] is True


def test_reactivate_doctor_not_found():
    """Test attempting to reactivate a doctor ID that does not exist."""
    doctors = {
        "D001": {"name": "Dr. Smith", "active": False}
    }
    success, message = reactivate_doctor(doctors, "D999")
    
    assert success is False
    assert message == "Doctor not found"


def test_reactivate_doctor_empty_dictionary():
    """Test reacting a doctor when the doctors dictionary is empty."""
    doctors = {}
    success, message = reactivate_doctor(doctors, "D001")
    
    assert success is False
    assert message == "Doctor not found"
    assert doctors == {}
