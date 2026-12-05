import pytest
from patient import discharge_patient


def test_discharge_patient_success():
    patients = {
        "P001": {"name": "Alice", "admitted": True, "ward": "ICU"},
        "P002": {"name": "Bob", "admitted": True, "ward": "General"},
    }
    success, msg = discharge_patient(patients, "P001")
    assert success is True
    assert msg == "Patient discharged"
    assert patients["P001"]["admitted"] is False
    assert patients["P001"]["ward"] is None
    assert patients["P002"]["admitted"] is True
    assert patients["P002"]["ward"] == "General"


def test_discharge_patient_not_found():
    patients = {"P001": {"name": "Alice", "admitted": True, "ward": "ICU"}}
    success, msg = discharge_patient(patients, "P999")
    assert success is False
    assert msg == "Patient not found"


def test_discharge_patient_empty_patients():
    success, msg = discharge_patient({}, "P001")
    assert success is False
    assert msg == "Patient not found"


def test_discharge_patient_not_admitted():
    patients = {"P001": {"name": "Alice", "admitted": False, "ward": None}}
    success, msg = discharge_patient(patients, "P001")
    assert success is False
    assert msg == "Patient is not admitted"
    assert patients["P001"]["admitted"] is False
    assert patients["P001"]["ward"] is None


def test_discharge_patient_admitted_with_none_ward():
    patients = {"P001": {"name": "Alice", "admitted": True, "ward": None}}
    success, msg = discharge_patient(patients, "P001")
    assert success is True
    assert msg == "Patient discharged"
    assert patients["P001"]["admitted"] is False
    assert patients["P001"]["ward"] is None


def test_discharge_patient_invalid_patients_type():
    with pytest.raises(TypeError):
        discharge_patient(None, "P001")


def test_discharge_patient_missing_admitted_key():
    patients = {"P001": {"name": "Alice"}}
    with pytest.raises(KeyError):
        discharge_patient(patients, "P001")
