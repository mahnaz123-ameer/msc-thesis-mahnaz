import pytest
from patient import add_medical_history


def test_add_medical_history_normal():
    patients = {"P1": {"name": "Bob", "medical_history": []}}
    ok, msg = add_medical_history(patients, "P1", "Hypertension")
    assert ok is True
    assert msg == "Medical history updated"
    assert patients["P1"]["medical_history"] == ["Hypertension"]


def test_add_medical_history_strips_whitespace():
    patients = {"P1": {"name": "Bob", "medical_history": ["Diabetes"]}}
    ok, msg = add_medical_history(patients, "P1", "  Asthma \n ")
    assert ok is True
    assert msg == "Medical history updated"
    assert patients["P1"]["medical_history"] == ["Diabetes", "Asthma"]


def test_add_medical_history_empty_or_whitespace():
    patients = {"P1": {"name": "Bob", "medical_history": []}}
    for bad in ("", "   ", "\t\n"):
        ok, msg = add_medical_history(patients, "P1", bad)
        assert ok is False
        assert msg == "Condition cannot be empty"
    assert patients["P1"]["medical_history"] == []


def test_add_medical_history_patient_not_found():
    patients = {}
    ok, msg = add_medical_history(patients, "P999", "Asthma")
    assert ok is False
    assert msg == "Patient not found"


def test_add_medical_history_invalid_inputs():
    with pytest.raises(TypeError):
        add_medical_history(None, "P1", "Asthma")
    patients = {"P1": {"name": "Bob", "medical_history": []}}
    with pytest.raises(AttributeError):
        add_medical_history(patients, "P1", None)
    with pytest.raises(KeyError):
        add_medical_history({"P1": {"name": "Bob"}}, "P1", "Asthma")
