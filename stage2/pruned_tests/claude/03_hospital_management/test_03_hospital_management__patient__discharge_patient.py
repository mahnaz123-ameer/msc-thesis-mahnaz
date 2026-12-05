import pytest
from patient import discharge_patient


def _patients(admitted=True, ward="ICU"):
    return {"P1": {"name": "Dan", "admitted": admitted, "ward": ward}}


def test_discharge_success():
    p = _patients()
    assert discharge_patient(p, "P1") == (True, "Patient discharged")
    assert p["P1"]["admitted"] is False
    assert p["P1"]["ward"] is None


def test_discharge_not_admitted():
    p = _patients(admitted=False, ward=None)
    assert discharge_patient(p, "P1") == (False, "Patient is not admitted")


def test_discharge_twice():
    p = _patients()
    discharge_patient(p, "P1")
    assert discharge_patient(p, "P1") == (False, "Patient is not admitted")


def test_discharge_patient_not_found():
    p = _patients()
    assert discharge_patient(p, "P2") == (False, "Patient not found")
    assert p["P1"]["admitted"] is True


def test_discharge_empty_patients():
    assert discharge_patient({}, "P1") == (False, "Patient not found")


def test_falsy_admitted_value_treated_as_not_admitted():
    p = {"P1": {"admitted": 0, "ward": "ICU"}}
    assert discharge_patient(p, "P1") == (False, "Patient is not admitted")
    assert p["P1"]["ward"] == "ICU"


def test_other_patients_unaffected():
    p = {"P1": {"admitted": True, "ward": "A"}, "P2": {"admitted": True, "ward": "B"}}
    discharge_patient(p, "P1")
    assert p["P2"] == {"admitted": True, "ward": "B"}


def test_missing_admitted_key_raises():
    with pytest.raises(KeyError):
        discharge_patient({"P1": {}}, "P1")
