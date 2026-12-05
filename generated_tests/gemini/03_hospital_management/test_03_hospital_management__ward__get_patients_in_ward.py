import pytest
from ward import get_patients_in_ward


def test_get_patients_in_ward_normal():
    """Test retrieving patients from a ward that exists and has patients."""
    wards = {
        "ICU": {
            "patients": ["Alice", "Bob"]
        },
        "General": {
            "patients": ["Charlie"]
        }
    }
    assert get_patients_in_ward(wards, "ICU") == ["Alice", "Bob"]
    assert get_patients_in_ward(wards, "General") == ["Charlie"]


def test_get_patients_in_ward_empty_ward():
    """Test retrieving patients from a ward that exists but has no patients."""
    wards = {
        "ICU": {
            "patients": []
        }
    }
    assert get_patients_in_ward(wards, "ICU") == []


def test_get_patients_in_ward_nonexistent_ward():
    """Test retrieving patients from a ward_id that is not in the wards dictionary."""
    wards = {
        "ICU": {
            "patients": ["Alice", "Bob"]
        }
    }
    assert get_patients_in_ward(wards, "Pediatrics") == []


def test_get_patients_in_ward_empty_wards_dict():
    """Test retrieving patients when the wards dictionary is empty."""
    wards = {}
    assert get_patients_in_ward(wards, "ICU") == []


def test_get_patients_in_ward_invalid_ward_id_type():
    """Test passing an invalid type for ward_id (e.g., None or int instead of string)."""
    wards = {
        "ICU": {
            "patients": ["Alice"]
        },
        101: {
            "patients": ["Bob"]
        }
    }
    # Key does not exist
    assert get_patients_in_ward(wards, None) == []
    # Key exists as an integer
    assert get_patients_in_ward(wards, 101) == ["Bob"]
