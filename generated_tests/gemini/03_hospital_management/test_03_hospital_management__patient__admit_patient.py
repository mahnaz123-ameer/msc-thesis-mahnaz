import pytest
from patient import admit_patient


def test_admit_patient_success():
    patients = {
        "P001": {"name": "Alice", "admitted": False, "ward": None},
        "P002": {"name": "Bob", "admitted": False, "ward": None},
    }
    success, msg = admit_patient(patients, "P001", "ICU")
    assert success is True
    assert msg == "Patient admitted to ICU"
    assert patients["P001"]["admitted"] is True
    assert patients["P001"]["ward"] == "ICU"
    assert patients["P002"]["admitted"] is False
    assert patients["P002"]["ward"] is None


def test_admit_patient_not_found():
    patients = {"P001": {"name": "Alice", "admitted": False, "ward": None}}
    success, msg = admit_patient(patients, "P999", "General")
    assert success is False
    assert msg == "Patient not found"


def test_admit_patient_empty_patients():
    patients = {}
    success, msg = admit_patient(patients, "P001", "General")
    assert success is False
    assert msg == "Patient not found"


def test_admit_patient_already_admitted():
    patients = {"P001": {"name": "Alice", "admitted": True, "ward": "Cardiology"}}
    success, msg = admit_patient(patients, "P001", "ICU")
    assert success is False
    assert msg == "Patient already admitted"
    assert patients["P001"]["ward"] == "Cardiology"


def test_admit_patient_edge_empty_ward():
    patients = {"P001": {"name": "Alice", "admitted": False, "ward": None}}
    success, msg = admit_patient(patients, "P001", "")
    assert success is True
    assert msg == "Patient admitted to "
    assert patients["P001"]["admitted"] is True
    assert patients["P001"]["ward"] == ""


def test_admit_patient_invalid_patients_type():
    with pytest.raises(TypeError):
        admit_patient(None, "P001", "ICU")


def test_admit_patient_missing_admitted_key():
    patients = {"P001": {"name": "Alice"}}
    with pytest.raises(KeyError):
        admit_patient(patients, "P001", "ICU")
