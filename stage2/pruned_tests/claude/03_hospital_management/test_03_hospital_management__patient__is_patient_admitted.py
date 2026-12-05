import pytest
from patient import is_patient_admitted


@pytest.fixture
def patients():
    return {
        "P1": {"name": "Ali", "admitted": True},
        "P2": {"name": "Sara", "admitted": False},
    }


def test_admitted_patient_returns_true(patients):
    assert is_patient_admitted(patients, "P1") is True


def test_not_admitted_patient_returns_false(patients):
    assert is_patient_admitted(patients, "P2") is False


def test_unknown_patient_returns_false(patients):
    assert is_patient_admitted(patients, "P99") is False


def test_empty_patients_returns_false():
    assert is_patient_admitted({}, "P1") is False


def test_none_patient_id_returns_false(patients):
    assert is_patient_admitted(patients, None) is False


def test_patient_id_case_sensitive(patients):
    assert is_patient_admitted(patients, "p1") is False


def test_status_change_reflected(patients):
    patients["P2"]["admitted"] = True
    assert is_patient_admitted(patients, "P2") is True


def test_returns_stored_value_as_is():
    patients = {"P1": {"admitted": "yes"}}
    assert is_patient_admitted(patients, "P1") == "yes"


def test_does_not_modify_patients(patients):
    before = {k: dict(v) for k, v in patients.items()}
    is_patient_admitted(patients, "P1")
    assert patients == before


def test_missing_admitted_key_raises_key_error():
    with pytest.raises(KeyError):
        is_patient_admitted({"P1": {"name": "Ali"}}, "P1")


def test_unhashable_id_raises_type_error(patients):
    with pytest.raises(TypeError):
        is_patient_admitted(patients, ["P1"])
