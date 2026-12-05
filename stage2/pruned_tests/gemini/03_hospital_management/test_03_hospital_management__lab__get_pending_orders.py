import pytest
from lab import get_pending_orders


def test_returns_only_pending_orders():
    orders = {
        "L001": {"status": "pending", "patient_id": "P1"},
        "L002": {"status": "completed", "patient_id": "P2"},
        "L003": {"status": "cancelled", "patient_id": "P3"},
        "L004": {"status": "pending", "patient_id": "P4"},
    }
    assert get_pending_orders(orders) == {
        "L001": {"status": "pending", "patient_id": "P1"},
        "L004": {"status": "pending", "patient_id": "P4"},
    }


def test_no_pending_orders_returns_empty():
    orders = {
        "L001": {"status": "completed"},
        "L002": {"status": "cancelled"},
    }
    assert get_pending_orders(orders) == {}


def test_empty_orders_returns_empty():
    assert get_pending_orders({}) == {}


def test_case_sensitive_status():
    orders = {
        "L001": {"status": "Pending"},
        "L002": {"status": "PENDING"},
        "L003": {"status": "pending"},
    }
    assert get_pending_orders(orders) == {"L003": {"status": "pending"}}


def test_missing_status_key_raises_key_error():
    orders = {"L001": {"patient_id": "P1"}}
    with pytest.raises(KeyError):
        get_pending_orders(orders)


def test_none_orders_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_pending_orders(None)
