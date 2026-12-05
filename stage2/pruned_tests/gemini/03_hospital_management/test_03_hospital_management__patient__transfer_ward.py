import pytest
from patient import transfer_ward


def test_transfer_ward_success():
    patients = {
        "P1": {"name": "Alice", "admitted": True, "ward": "W1"},
        "P2": {"name": "Bob", "admitted": True, "ward": "W2"},
    }
    ok, msg = transfer_ward(patients, "P1", "W3")
    assert ok is True
    assert msg == "Transferred to W3"
    assert patients["P1"]["ward"] == "W3"
    assert patients["P2"]["ward"] == "W2"


def test_transfer_ward_same_ward():
    patients = {"P1": {"name": "Alice", "admitted": True, "ward": "W1"}}
    ok, msg = transfer_ward(patients, "P1", "W1")
    assert ok is True
    assert msg == "Transferred to W1"
    assert patients["P1"]["ward"] == "W1"


def test_transfer_ward_patient_not_found():
    patients = {"P1": {"name": "Alice", "admitted": True, "ward": "W1"}}
    ok, msg = transfer_ward(patients, "P999", "W2")
    assert ok is False
    assert msg == "Patient not found"


def test_transfer_ward_empty_patients():
    ok, msg = transfer_ward({}, "P1", "W2")
    assert ok is False
    assert msg == "Patient not found"


def test_transfer_ward_not_admitted():
    patients = {"P1": {"name": "Alice", "admitted": False, "ward": None}}
    ok, msg = transfer_ward(patients, "P1", "W2")
    assert ok is False
    assert msg == "Patient is not admitted"
    assert patients["P1"]["ward"] is None


def test_transfer_ward_invalid_inputs():
    with pytest.raises(TypeError):
        transfer_ward(None, "P1", "W2")
    with pytest.raises(KeyError):
        transfer_ward({"P1": {"name": "Alice"}}, "P1", "W2")
