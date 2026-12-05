import pytest
from patient import admit_patient


def _patients(admitted=False):
    return {"P1": {"name": "Carol", "admitted": admitted, "ward": None}}


def test_admit_success():
    p = _patients()
    assert admit_patient(p, "P1", "ICU") == (True, "Patient admitted to ICU")
    assert p["P1"]["admitted"] is True
    assert p["P1"]["ward"] == "ICU"


def test_admit_message_includes_ward():
    p = _patients()
    ok, msg = admit_patient(p, "P1", "Ward 3B")
    assert ok is True
    assert msg == "Patient admitted to Ward 3B"


def test_admit_empty_ward_name():
    p = _patients()
    assert admit_patient(p, "P1", "") == (True, "Patient admitted to ")
    assert p["P1"]["ward"] == ""


def test_already_admitted():
    p = _patients(admitted=True)
    p["P1"]["ward"] = "General"
    assert admit_patient(p, "P1", "ICU") == (False, "Patient already admitted")
    assert p["P1"]["ward"] == "General"


def test_admit_twice():
    p = _patients()
    admit_patient(p, "P1", "ICU")
    assert admit_patient(p, "P1", "General") == (False, "Patient already admitted")
    assert p["P1"]["ward"] == "ICU"


def test_patient_not_found():
    assert admit_patient(_patients(), "P2", "ICU") == (False, "Patient not found")


def test_empty_patients():
    assert admit_patient({}, "P1", "ICU") == (False, "Patient not found")


def test_admit_adds_ward_key_if_missing():
    p = {"P1": {"admitted": False}}
    admit_patient(p, "P1", "ICU")
    assert p["P1"]["ward"] == "ICU"


def test_missing_admitted_key_raises():
    with pytest.raises(KeyError):
        admit_patient({"P1": {}}, "P1", "ICU")
