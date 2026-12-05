import pytest
from doctor import increment_patients_seen


def test_increment_patients_seen_success():
    """Test successfully incrementing the patient count for an existing doctor."""
    doctors = {
        1: {"name": "Dr. Smith", "patients_seen": 5}
    }
    
    success, message = increment_patients_seen(doctors, 1)
    
    assert success is True
    assert message == "Patient count updated"
    assert doctors[1]["patients_seen"] == 6


def test_increment_patients_seen_multiple_times():
    """Test incrementing the patient count multiple times sequentially."""
    doctors = {
        "doc_100": {"name": "Dr. House", "patients_seen": 0}
    }
    
    success1, msg1 = increment_patients_seen(doctors, "doc_100")
    success2, msg2 = increment_patients_seen(doctors, "doc_100")
    
    assert success1 is True
    assert success2 is True
    assert doctors["doc_100"]["patients_seen"] == 2


def test_increment_patients_seen_doctor_not_found():
    """Test attempting to increment the count for a doctor ID that does not exist."""
    doctors = {
        1: {"name": "Dr. Smith", "patients_seen": 5}
    }
    
    success, message = increment_patients_seen(doctors, 999)
    
    assert success is False
    assert message == "Doctor not found"
    # Ensure dictionary was not modified
    assert doctors[1]["patients_seen"] == 5


def test_increment_patients_seen_empty_dictionary():
    """Test attempting to increment the count when the doctors dictionary is empty."""
    doctors = {}
    
    success, message = increment_patients_seen(doctors, 1)
    
    assert success is False
    assert message == "Doctor not found"
    assert doctors == {}
