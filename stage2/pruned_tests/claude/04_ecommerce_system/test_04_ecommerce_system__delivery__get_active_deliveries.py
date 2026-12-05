import pytest
from delivery import get_active_deliveries


def _deliveries():
    return {
        "D1": {"status": "dispatched"},
        "D2": {"status": "in_transit"},
        "D3": {"status": "out_for_delivery"},
        "D4": {"status": "delivered"},
        "D5": {"status": "pending"},
        "D6": {"status": "returned"},
    }


def test_returns_active_only():
    assert set(get_active_deliveries(_deliveries())) == {"D1", "D2", "D3"}


@pytest.mark.parametrize("status", ["dispatched", "in_transit", "out_for_delivery"])
def test_each_active_status(status):
    assert get_active_deliveries({"D": {"status": status}}) == {"D": {"status": status}}


@pytest.mark.parametrize("status", ["delivered", "pending", "returned", "cancelled", "", "IN_TRANSIT"])
def test_inactive_statuses(status):
    assert get_active_deliveries({"D": {"status": status}}) == {}


def test_empty():
    assert get_active_deliveries({}) == {}


def test_returns_same_objects():
    deliveries = _deliveries()
    assert get_active_deliveries(deliveries)["D2"] is deliveries["D2"]


def test_does_not_mutate():
    deliveries = _deliveries()
    get_active_deliveries(deliveries)
    assert deliveries == _deliveries()


def test_substring_status_not_active():
    assert get_active_deliveries({"D": {"status": "transit"}}) == {}


def test_missing_status_raises():
    with pytest.raises(KeyError):
        get_active_deliveries({"D": {}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_active_deliveries(None)
