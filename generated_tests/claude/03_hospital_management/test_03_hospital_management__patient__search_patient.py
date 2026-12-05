import pytest
from patient import search_patient


@pytest.fixture
def patients():
    return {
        "P1": {"name": "Ali", "age": 30, "phone": "0300-1234567"},
        "P2": {"name": "Sara", "age": 25, "phone": "0311-7654321"},
    }


def test_search_existing_patient(patients):
    assert search_patient(patients, "P1") == {"name": "Ali", "age": 30, "phone": "0300-1234567"}


def test_search_returns_same_object(patients):
    assert search_patient(patients, "P2") is patients["P2"]


def test_search_unknown_patient_returns_none(patients):
    assert search_patient(patients, "P99") is None


def test_search_empty_patients_returns_none():
    assert search_patient({}, "P1") is None


def test_search_none_id_returns_none(patients):
    assert search_patient(patients, None) is None


def test_search_case_sensitive(patients):
    assert search_patient(patients, "p1") is None


def test_search_integer_ids():
    patients = {1: {"name": "Ali"}}
    assert search_patient(patients, 1) == {"name": "Ali"}
    assert search_patient(patients, "1") is None


def test_search_patient_with_empty_record():
    assert search_patient({"P1": {}}, "P1") == {}


def test_search_does_not_modify_patients(patients):
    before = {k: dict(v) for k, v in patients.items()}
    search_patient(patients, "P1")
    assert patients == before


def test_search_unhashable_id_raises_type_error(patients):
    with pytest.raises(TypeError):
        search_patient(patients, ["P1"])


def test_search_none_patients_raises_attribute_error():
    with pytest.raises(AttributeError):
        search_patient(None, "P1")
