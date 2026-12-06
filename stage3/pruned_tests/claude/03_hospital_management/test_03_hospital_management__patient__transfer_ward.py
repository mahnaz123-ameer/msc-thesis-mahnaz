import pytest
from patient import transfer_ward


def _patients():
    return {
        "P1": {"name": "Alice", "admitted": True, "ward": "General"},
        "P2": {"name": "Bob", "admitted": False, "ward": None},
    }


def test_transfer_success():
    patients = _patients()
    ok, msg = transfer_ward(patients, "P1", "ICU")
    assert ok is True
    assert msg == "Transferred to ICU"
    assert patients["P1"]["ward"] == "ICU"


def test_transfer_to_same_ward():
    patients = _patients()
    assert transfer_ward(patients, "P1", "General") == (True, "Transferred to General")
    assert patients["P1"]["ward"] == "General"


def test_patient_not_found():
    patients = _patients()
    assert transfer_ward(patients, "P99", "ICU") == (False, "Patient not found")


def test_not_admitted():
    patients = _patients()
    assert transfer_ward(patients, "P2", "ICU") == (False, "Patient is not admitted")
    assert patients["P2"]["ward"] is None


def test_empty_patients():
    assert transfer_ward({}, "P1", "ICU") == (False, "Patient not found")


def test_other_fields_unchanged():
    patients = _patients()
    transfer_ward(patients, "P1", "ICU")
    assert patients["P1"]["admitted"] is True
    assert patients["P1"]["name"] == "Alice"
    assert patients["P2"]["ward"] is None


def test_ward_none_allowed():
    patients = _patients()
    assert transfer_ward(patients, "P1", None) == (True, "Transferred to None")
    assert patients["P1"]["ward"] is None


def test_numeric_ward():
    patients = _patients()
    assert transfer_ward(patients, "P1", 5) == (True, "Transferred to 5")
    assert patients["P1"]["ward"] == 5


def test_multiple_transfers():
    patients = _patients()
    transfer_ward(patients, "P1", "ICU")
    transfer_ward(patients, "P1", "Surgery")
    assert patients["P1"]["ward"] == "Surgery"


def test_missing_admitted_key_raises():
    with pytest.raises(KeyError):
        transfer_ward({"P1": {"ward": "A"}}, "P1", "B")


def test_none_patients_raises():
    with pytest.raises(TypeError):
        transfer_ward(None, "P1", "ICU")
