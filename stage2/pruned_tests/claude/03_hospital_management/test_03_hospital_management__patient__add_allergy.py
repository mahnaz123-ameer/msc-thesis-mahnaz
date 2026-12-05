import pytest
from patient import add_allergy


def _patients():
    return {"P1": {"name": "Alice", "allergies": []}}


def test_add_allergy_success():
    p = _patients()
    assert add_allergy(p, "P1", "Penicillin") == (True, "Allergy recorded")
    assert p["P1"]["allergies"] == ["Penicillin"]


def test_add_multiple_allergies():
    p = _patients()
    add_allergy(p, "P1", "Penicillin")
    add_allergy(p, "P1", "Latex")
    assert p["P1"]["allergies"] == ["Penicillin", "Latex"]


def test_duplicate_allergy_rejected():
    p = _patients()
    add_allergy(p, "P1", "Penicillin")
    assert add_allergy(p, "P1", "Penicillin") == (False, "Allergy already recorded")
    assert p["P1"]["allergies"] == ["Penicillin"]


def test_duplicate_check_is_case_sensitive():
    p = _patients()
    add_allergy(p, "P1", "Penicillin")
    assert add_allergy(p, "P1", "penicillin") == (True, "Allergy recorded")
    assert len(p["P1"]["allergies"]) == 2


def test_empty_string_allergy_accepted():
    p = _patients()
    assert add_allergy(p, "P1", "") == (True, "Allergy recorded")


def test_patient_not_found():
    p = _patients()
    assert add_allergy(p, "P2", "Latex") == (False, "Patient not found")
    assert p["P1"]["allergies"] == []


def test_empty_patients():
    assert add_allergy({}, "P1", "Latex") == (False, "Patient not found")


def test_other_patient_unaffected():
    p = {"P1": {"allergies": []}, "P2": {"allergies": []}}
    add_allergy(p, "P1", "Latex")
    assert p["P2"]["allergies"] == []


def test_missing_allergies_key_raises():
    with pytest.raises(KeyError):
        add_allergy({"P1": {"name": "Alice"}}, "P1", "Latex")
