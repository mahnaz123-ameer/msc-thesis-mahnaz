import pytest
from patient import add_medical_history


def _patients():
    return {"P1": {"name": "Bob", "medical_history": []}}


def test_add_condition_success():
    p = _patients()
    assert add_medical_history(p, "P1", "Diabetes") == (True, "Medical history updated")
    assert p["P1"]["medical_history"] == ["Diabetes"]


def test_condition_is_stripped():
    p = _patients()
    add_medical_history(p, "P1", "  Hypertension \n")
    assert p["P1"]["medical_history"] == ["Hypertension"]


def test_duplicates_allowed():
    p = _patients()
    add_medical_history(p, "P1", "Asthma")
    add_medical_history(p, "P1", "Asthma")
    assert p["P1"]["medical_history"] == ["Asthma", "Asthma"]


def test_order_preserved():
    p = _patients()
    add_medical_history(p, "P1", "A")
    add_medical_history(p, "P1", "B")
    assert p["P1"]["medical_history"] == ["A", "B"]


def test_empty_condition_rejected():
    p = _patients()
    assert add_medical_history(p, "P1", "") == (False, "Condition cannot be empty")
    assert p["P1"]["medical_history"] == []


def test_whitespace_condition_rejected():
    p = _patients()
    assert add_medical_history(p, "P1", "   \t ") == (False, "Condition cannot be empty")


def test_patient_not_found():
    assert add_medical_history(_patients(), "P2", "Asthma") == (False, "Patient not found")


def test_not_found_checked_before_condition():
    assert add_medical_history({}, "P1", "") == (False, "Patient not found")


def test_none_condition_raises():
    with pytest.raises(AttributeError):
        add_medical_history(_patients(), "P1", None)


def test_missing_history_key_raises():
    with pytest.raises(KeyError):
        add_medical_history({"P1": {}}, "P1", "Asthma")
