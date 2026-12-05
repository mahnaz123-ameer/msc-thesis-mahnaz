import pytest
from patient import has_allergy


@pytest.fixture
def patients():
    return {
        "P1": {"name": "Ali", "allergies": ["penicillin", "peanuts"]},
        "P2": {"name": "Sara", "allergies": []},
    }


def test_patient_has_allergy(patients):
    assert has_allergy(patients, "P1", "penicillin") is True


def test_patient_has_second_allergy(patients):
    assert has_allergy(patients, "P1", "peanuts") is True


def test_patient_does_not_have_allergy(patients):
    assert has_allergy(patients, "P1", "latex") is False


def test_patient_with_no_allergies(patients):
    assert has_allergy(patients, "P2", "penicillin") is False


def test_unknown_patient_returns_false(patients):
    assert has_allergy(patients, "P99", "penicillin") is False


def test_empty_patients_returns_false():
    assert has_allergy({}, "P1", "penicillin") is False


def test_substance_case_sensitive(patients):
    assert has_allergy(patients, "P1", "Penicillin") is False


def test_empty_substance_not_matched(patients):
    assert has_allergy(patients, "P1", "") is False


def test_allergies_as_set():
    patients = {"P1": {"allergies": {"latex"}}}
    assert has_allergy(patients, "P1", "latex") is True


def test_none_patient_id_returns_false(patients):
    assert has_allergy(patients, None, "penicillin") is False


def test_does_not_modify_patients(patients):
    before = {k: {"name": v["name"], "allergies": list(v["allergies"])} for k, v in patients.items()}
    has_allergy(patients, "P1", "penicillin")
    assert patients == before


def test_missing_allergies_key_raises_key_error():
    with pytest.raises(KeyError):
        has_allergy({"P1": {"name": "Ali"}}, "P1", "penicillin")


def test_none_allergies_raises_type_error():
    with pytest.raises(TypeError):
        has_allergy({"P1": {"allergies": None}}, "P1", "penicillin")
