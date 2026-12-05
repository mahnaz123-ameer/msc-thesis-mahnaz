import pytest
from patient import add_allergy


def test_add_allergy_normal():
    patients = {"P1": {"name": "Alice", "allergies": ["Peanuts"]}}
    ok, msg = add_allergy(patients, "P1", "Penicillin")
    assert ok is True
    assert msg == "Allergy recorded"
    assert patients["P1"]["allergies"] == ["Peanuts", "Penicillin"]


def test_add_allergy_duplicate():
    patients = {"P1": {"name": "Alice", "allergies": ["Penicillin"]}}
    ok, msg = add_allergy(patients, "P1", "Penicillin")
    assert ok is False
    assert msg == "Allergy already recorded"
    assert patients["P1"]["allergies"] == ["Penicillin"]


def test_add_allergy_case_sensitive_distinct():
    patients = {"P1": {"name": "Alice", "allergies": ["Penicillin"]}}
    ok, msg = add_allergy(patients, "P1", "penicillin")
    assert ok is True
    assert msg == "Allergy recorded"
    assert patients["P1"]["allergies"] == ["Penicillin", "penicillin"]


def test_add_allergy_patient_not_found():
    patients = {}
    ok, msg = add_allergy(patients, "P999", "Penicillin")
    assert ok is False
    assert msg == "Patient not found"


def test_add_allergy_invalid_inputs():
    with pytest.raises(TypeError):
        add_allergy(None, "P1", "Penicillin")
    with pytest.raises(KeyError):
        add_allergy({"P1": {"name": "Alice"}}, "P1", "Penicillin")
