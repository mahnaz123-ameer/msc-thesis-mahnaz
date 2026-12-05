import pytest
from patient import search_patient


def test_search_patient_found():
    """Test searching for a patient that exists in the dictionary."""
    patients = {
        "P001": {"name": "Alice Smith", "age": 30},
        "P002": {"name": "Bob Jones", "age": 45}
    }
    result = search_patient(patients, "P001")
    assert result == {"name": "Alice Smith", "age": 30}


def test_search_patient_not_found():
    """Test searching for a patient ID that does not exist in the dictionary."""
    patients = {
        "P001": {"name": "Alice Smith", "age": 30}
    }
    result = search_patient(patients, "P999")
    assert result is None


def test_search_patient_empty_dictionary():
    """Test searching in an empty patients dictionary."""
    patients = {}
    result = search_patient(patients, "P001")
    assert result is None


def test_search_patient_none_id():
    """Test searching with None as the patient_id."""
    patients = {
        "P001": {"name": "Alice Smith", "age": 30},
        None: {"name": "Unknown", "age": 0}
    }
    result = search_patient(patients, None)
    assert result == {"name": "Unknown", "age": 0}


def test_search_patient_integer_id():
    """Test searching using integer IDs instead of strings."""
    patients = {
        1: {"name": "Charlie Brown", "age": 10},
        2: {"name": "Lucy Van Pelt", "age": 9}
    }
    result = search_patient(patients, 2)
    assert result == {"name": "Lucy Van Pelt", "age": 9}
