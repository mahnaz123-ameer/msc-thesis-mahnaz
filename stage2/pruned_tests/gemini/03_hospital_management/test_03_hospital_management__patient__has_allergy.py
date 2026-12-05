import pytest
from patient import has_allergy


def test_has_allergy_true():
    """Test when the patient has the specified allergy."""
    patients = {
        "P001": {
            "name": "John Doe",
            "allergies": ["penicillin", "peanuts"]
        }
    }
    assert has_allergy(patients, "P001", "penicillin") is True
    assert has_allergy(patients, "P001", "peanuts") is True


def test_has_allergy_false_substance_not_present():
    """Test when the patient exists but does not have the specified allergy."""
    patients = {
        "P001": {
            "name": "John Doe",
            "allergies": ["penicillin"]
        }
    }
    assert has_allergy(patients, "P001", "peanuts") is False


def test_has_allergy_patient_not_found():
    """Test when the patient_id does not exist in the patients dictionary."""
    patients = {
        "P001": {
            "name": "John Doe",
            "allergies": ["penicillin"]
        }
    }
    assert has_allergy(patients, "P999", "penicillin") is False


def test_has_allergy_empty_patients():
    """Test with an empty patients dictionary."""
    patients = {}
    assert has_allergy(patients, "P001", "penicillin") is False


def test_has_allergy_empty_allergies_list():
    """Test when the patient has no allergies listed."""
    patients = {
        "P002": {
            "name": "Jane Doe",
            "allergies": []
        }
    }
    assert has_allergy(patients, "P002", "penicillin") is False


def test_has_allergy_case_sensitivity():
    """Test that the allergy check is case-sensitive (or behaves as expected per implementation)."""
    patients = {
        "P001": {
            "name": "John Doe",
            "allergies": ["Penicillin"]
        }
    }
    assert has_allergy(patients, "P001", "penicillin") is False
    assert has_allergy(patients, "P001", "Penicillin") is True
