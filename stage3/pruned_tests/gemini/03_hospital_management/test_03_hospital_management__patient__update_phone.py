from patient import update_phone
import pytest


def test_update_phone_success():
    """Test successfully updating an existing patient's phone number."""
    patients = {
        "P001": {"name": "Alice Smith", "phone": "555-0100"},
        "P002": {"name": "Bob Jones", "phone": "555-0200"},
    }

    success, message = update_phone(patients, "P001", "555-9999")

    assert success is True
    assert message == "Phone updated"
    assert patients["P001"]["phone"] == "555-9999"
    # Ensure other patient data is unaffected
    assert patients["P002"]["phone"] == "555-0200"


def test_update_phone_patient_not_found():
    """Test updating phone number for a patient ID that does not exist."""
    patients = {
        "P001": {"name": "Alice Smith", "phone": "555-0100"},
    }

    success, message = update_phone(patients, "P999", "555-9999")

    assert success is False
    assert message == "Patient not found"
    # Verify dictionary remains unchanged
    assert patients == {"P001": {"name": "Alice Smith", "phone": "555-0100"}}


def test_update_phone_empty_dictionary():
    """Test updating phone number when the patients dictionary is empty."""
    patients = {}

    success, message = update_phone(patients, "P001", "555-1234")

    assert success is False
    assert message == "Patient not found"
    assert patients == {}


def test_update_phone_with_none_values():
    """Test handling of None values for new_phone or patient_id."""
    patients = {
        "P001": {"name": "Alice Smith", "phone": "555-0100"},
    }

    # Updating with None as a valid phone value representation
    success, message = update_phone(patients, "P001", None)
    assert success is True
    assert message == "Phone updated"
    assert patients["P001"]["phone"] is None

    # Searching with None as patient_id
    success, message = update_phone(patients, None, "555-1234")
    assert success is False
    assert message == "Patient not found"
