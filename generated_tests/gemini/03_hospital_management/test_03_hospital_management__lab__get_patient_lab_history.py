import pytest
from lab import get_patient_lab_history


def test_returns_matching_patient_orders():
    orders = {
        "L001": {"patient_id": "P1", "status": "completed"},
        "L002": {"patient_id": "P2", "status": "pending"},
        "L003": {"patient_id": "P1", "status": "pending"},
    }
    res = get_patient_lab_history(orders, "P1")
    assert res == {
        "L001": {"patient_id": "P1", "status": "completed"},
        "L003": {"patient_id": "P1", "status": "pending"},
    }


def test_no_matching_patient_returns_empty():
    orders = {"L001": {"patient_id": "P1"}}
    assert get_patient_lab_history(orders, "P999") == {}


def test_empty_orders_returns_empty():
    assert get_patient_lab_history({}, "P1") == {}


def test_patient_id_type_mismatch_and_none():
    orders = {"L001": {"patient_id": "10"}}
    assert get_patient_lab_history(orders, 10) == {}
    assert get_patient_lab_history(orders, None) == {}


def test_missing_patient_id_key_raises_key_error():
    orders = {"L001": {"status": "pending"}}
    with pytest.raises(KeyError):
        get_patient_lab_history(orders, "P1")


def test_none_orders_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_patient_lab_history(None, "P1")
