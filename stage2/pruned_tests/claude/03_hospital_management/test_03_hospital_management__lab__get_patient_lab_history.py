import pytest
from lab import get_patient_lab_history


def _orders():
    return {
        "L1": {"patient_id": "P1", "doctor_id": "D1"},
        "L2": {"patient_id": "P2", "doctor_id": "D1"},
        "L3": {"patient_id": "P1", "doctor_id": "D2"},
    }


def test_returns_all_orders_for_patient():
    assert set(get_patient_lab_history(_orders(), "P1")) == {"L1", "L3"}


def test_single_order_for_patient():
    assert get_patient_lab_history(_orders(), "P2") == {"L2": {"patient_id": "P2", "doctor_id": "D1"}}


def test_unknown_patient_returns_empty():
    assert get_patient_lab_history(_orders(), "P99") == {}


def test_empty_orders():
    assert get_patient_lab_history({}, "P1") == {}


def test_values_are_original_objects():
    orders = _orders()
    assert get_patient_lab_history(orders, "P1")["L1"] is orders["L1"]


def test_input_unchanged():
    orders = _orders()
    get_patient_lab_history(orders, "P1")
    assert len(orders) == 3


def test_case_sensitive_patient_id():
    assert get_patient_lab_history(_orders(), "p1") == {}


def test_missing_patient_id_key_raises():
    with pytest.raises(KeyError):
        get_patient_lab_history({"L1": {"doctor_id": "D1"}}, "P1")


def test_none_orders_raises():
    with pytest.raises(AttributeError):
        get_patient_lab_history(None, "P1")
