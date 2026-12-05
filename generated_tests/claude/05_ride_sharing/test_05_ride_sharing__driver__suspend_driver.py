import pytest
from driver import suspend_driver


@pytest.fixture
def drivers():
    return {
        "D1": {"name": "Alice", "active": True, "online": True, "verified": True},
        "D2": {"name": "Bob", "active": True, "online": False, "verified": True},
    }


def test_suspend_existing_driver_returns_success(drivers):
    assert suspend_driver(drivers, "D1", "Fraud") == (True, "Driver suspended")


def test_suspend_sets_active_and_online_false(drivers):
    suspend_driver(drivers, "D1", "Fraud")
    assert drivers["D1"]["active"] is False
    assert drivers["D1"]["online"] is False


def test_suspend_stores_reason(drivers):
    suspend_driver(drivers, "D1", "Low rating")
    assert drivers["D1"]["suspension_reason"] == "Low rating"


def test_suspend_keeps_other_fields(drivers):
    suspend_driver(drivers, "D1", "Fraud")
    assert drivers["D1"]["name"] == "Alice"
    assert drivers["D1"]["verified"] is True


def test_suspend_does_not_affect_other_drivers(drivers):
    suspend_driver(drivers, "D1", "Fraud")
    assert drivers["D2"]["active"] is True
    assert "suspension_reason" not in drivers["D2"]


def test_suspend_twice_overwrites_reason(drivers):
    suspend_driver(drivers, "D1", "First")
    result = suspend_driver(drivers, "D1", "Second")
    assert result == (True, "Driver suspended")
    assert drivers["D1"]["suspension_reason"] == "Second"


def test_suspend_with_empty_reason(drivers):
    assert suspend_driver(drivers, "D1", "")[0] is True
    assert drivers["D1"]["suspension_reason"] == ""


def test_suspend_with_none_reason(drivers):
    assert suspend_driver(drivers, "D1", None)[0] is True
    assert drivers["D1"]["suspension_reason"] is None


def test_suspend_already_inactive_driver(drivers):
    drivers["D1"]["active"] = False
    drivers["D1"]["online"] = False
    assert suspend_driver(drivers, "D1", "Again") == (True, "Driver suspended")


def test_suspend_driver_with_minimal_record():
    drivers = {"D1": {}}
    suspend_driver(drivers, "D1", "r")
    assert drivers["D1"] == {"active": False, "online": False, "suspension_reason": "r"}


def test_suspend_unknown_driver_returns_failure(drivers):
    assert suspend_driver(drivers, "X", "Fraud") == (False, "Driver not found")


def test_suspend_unknown_driver_does_not_modify(drivers):
    snapshot = {k: dict(v) for k, v in drivers.items()}
    suspend_driver(drivers, "X", "Fraud")
    assert drivers == snapshot


def test_suspend_empty_drivers():
    assert suspend_driver({}, "D1", "Fraud") == (False, "Driver not found")


def test_suspend_none_drivers_raises_type_error():
    with pytest.raises(TypeError):
        suspend_driver(None, "D1", "Fraud")


def test_suspend_unhashable_id_raises_type_error(drivers):
    with pytest.raises(TypeError):
        suspend_driver(drivers, {"id": "D1"}, "Fraud")
