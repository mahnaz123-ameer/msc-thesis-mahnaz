import pytest
from lab import get_lab_orders_by_doctor


def _orders():
    return {
        "L1": {"doctor_id": "D1", "patient_id": "P1"},
        "L2": {"doctor_id": "D2", "patient_id": "P2"},
        "L3": {"doctor_id": "D1", "patient_id": "P3"},
    }


def test_returns_orders_for_doctor():
    result = get_lab_orders_by_doctor(_orders(), "D1")
    assert set(result) == {"L1", "L3"}


def test_single_match():
    result = get_lab_orders_by_doctor(_orders(), "D2")
    assert result == {"L2": {"doctor_id": "D2", "patient_id": "P2"}}


def test_no_match_returns_empty():
    assert get_lab_orders_by_doctor(_orders(), "D99") == {}


def test_empty_orders_returns_empty():
    assert get_lab_orders_by_doctor({}, "D1") == {}


def test_returned_values_are_same_objects():
    orders = _orders()
    result = get_lab_orders_by_doctor(orders, "D1")
    assert result["L1"] is orders["L1"]


def test_does_not_mutate_input():
    orders = _orders()
    get_lab_orders_by_doctor(orders, "D1")
    assert len(orders) == 3


def test_doctor_id_type_sensitive():
    orders = {"L1": {"doctor_id": 1}}
    assert get_lab_orders_by_doctor(orders, "1") == {}
    assert get_lab_orders_by_doctor(orders, 1) == {"L1": {"doctor_id": 1}}


def test_none_doctor_id():
    assert get_lab_orders_by_doctor(_orders(), None) == {}


def test_missing_doctor_id_key_raises():
    with pytest.raises(KeyError):
        get_lab_orders_by_doctor({"L1": {"patient_id": "P1"}}, "D1")


def test_none_orders_raises():
    with pytest.raises(AttributeError):
        get_lab_orders_by_doctor(None, "D1")
