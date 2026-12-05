import pytest
from doctor import is_doctor_active


def test_doctor_active_true():
    """Test that function returns True when doctor exists and is active."""
    doctors = {
        101: {"name": "Dr. Smith", "active": True},
        102: {"name": "Dr. Jones", "active": False}
    }
    assert is_doctor_active(doctors, 101) is True


def test_doctor_active_false():
    """Test that function returns False when doctor exists but is inactive."""
    doctors = {
        101: {"name": "Dr. Smith", "active": True},
        102: {"name": "Dr. Jones", "active": False}
    }
    assert is_doctor_active(doctors, 102) is False


def test_doctor_not_found():
    """Test that function returns False when doctor_id is not in the dictionary."""
    doctors = {
        101: {"name": "Dr. Smith", "active": True}
    }
    assert is_doctor_active(doctors, 999) is False


def test_empty_doctors_dictionary():
    """Test that function handles an empty dictionary gracefully."""
    doctors = {}
    assert is_doctor_active(doctors, 101) is False


def test_different_id_types():
    """Test handling of string keys vs integer keys."""
    doctors = {
        "doc_1": {"name": "Dr. House", "active": True}
    }
    assert is_doctor_active(doctors, "doc_1") is True
    assert is_doctor_active(doctors, 1) is False
