import pytest
from patient import is_patient_admitted


def test_patient_is_admitted():
    patients = {
        "P001": {"name": "Alice", "admitted": True},
        "P002": {"name": "Bob", "admitted": False},
    }
    assert is_patient_admitted(patients, "P001") is True


def test_patient_is_not_admitted():
    patients = {
        "P001": {"name": "Alice", "admitted": True},
        "P002": {"name": "Bob", "admitted": False},
    }
    assert is_patient_admitted(patients, "P002") is False


def test_patient_id_not_found():
    patients = {
        "P001": {"name": "Alice", "admitted": True},
    }
    assert is_patient_admitted(patients, "P999") is False


def test_empty_patients_dictionary():
    patients = {}
    assert is_patient_admitted(patients, "P001") is False


def test_invalid_patient_id_type():
    patients = {
        "123": {"name": "Alice", "admitted": True},
    }
    # Passing an integer when keys are strings
    assert is_patient_admitted(patients, 123) is False
