import pytest
from lab import get_lab_orders_by_doctor


def test_returns_matching_doctor_orders():
    orders = {
        "L001": {"doctor_id": "D1", "patient_id": "P1"},
        "L002": {"doctor_id": "D2", "patient_id": "P2"},
        "L003": {"doctor_id": "D1", "patient_id": "P3"},
    }
    res = get_lab_orders_by_doctor(orders, "D1")
    assert res == {
        "L001": {"doctor_id": "D1", "patient_id": "P1"},
        "L003": {"doctor_id": "D1", "patient_id": "P3"},
    }


def test_no_matching_doctor_returns_empty():
    orders = {"L001": {"doctor_id": "D1"}}
    assert get_lab_orders_by_doctor(orders, "D999") == {}


def test_empty_orders_returns_empty():
    assert get_lab_orders_by_doctor({}, "D1") == {}


def test_doctor_id_type_mismatch_and_none():
    orders = {"L001": {"doctor_id": "1"}}
    assert get_lab_orders_by_doctor(orders, 1) == {}
    assert get_lab_orders_by_doctor(orders, None) == {}


def test_missing_doctor_id_key_raises_key_error():
    orders = {"L001": {"patient_id": "P1"}}
    with pytest.raises(KeyError):
        get_lab_orders_by_doctor(orders, "D1")


def test_none_orders_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_lab_orders_by_doctor(None, "D1")
