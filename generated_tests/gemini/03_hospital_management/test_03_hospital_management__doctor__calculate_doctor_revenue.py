import pytest
from doctor import calculate_doctor_revenue


def test_calculate_doctor_revenue_normal():
    """Test normal calculation of doctor revenue."""
    doctors = {
        1: {"name": "Dr. Smith", "consultation_fee": 150.0},
        2: {"name": "Dr. Jones", "consultation_fee": 200.0}
    }
    
    # 150.0 * 5 patients = 750.0
    assert calculate_doctor_revenue(doctors, 1, 5) == 750.0
    
    # 200.0 * 0 patients = 0.0
    assert calculate_doctor_revenue(doctors, 2, 0) == 0.0


def test_calculate_doctor_revenue_non_existent_doctor():
    """Test returning None when the doctor_id is not in the doctors dictionary."""
    doctors = {
        1: {"name": "Dr. Smith", "consultation_fee": 150.0}
    }
    
    assert calculate_doctor_revenue(doctors, 999, 5) is None


def test_calculate_doctor_revenue_edge_cases():
    """Test edge cases such as zero fees, negative patients, or float patients."""
    doctors = {
        1: {"name": "Dr. Free", "consultation_fee": 0.0},
        2: {"name": "Dr. House", "consultation_fee": 250.0}
    }
    
    # Zero fee doctor
    assert calculate_doctor_revenue(doctors, 1, 10) == 0.0
    
    # Negative patients (if allowed by domain logic, multiplication still applies)
    assert calculate_doctor_revenue(doctors, 2, -2) == -500.0


def test_calculate_doctor_revenue_empty_dictionary():
    """Test behavior when the doctors dictionary is empty."""
    doctors = {}
    
    assert calculate_doctor_revenue(doctors, 1, 5) is None
