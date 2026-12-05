import pytest
from driver import verify_driver


@pytest.fixture
def drivers():
    return {
        "D1": {"name": "Alice", "verified": False, "active": False, "online": False},
        "D2": {"name": "Bob", "verified": False, "active": False, "online": False},
    }


def test_verify_existing_driver_returns_success(drivers):
    assert verify_driver(drivers, "D1") == (True, "Driver verified and activated")


def test_verify_sets_verified_and_active(drivers):
    verify_driver(drivers, "D1")
    assert drivers["D1"]["verified"] is True
    assert drivers["D1"]["active"] is True


def test_verify_does_not_change_online(drivers):
    verify_driver(drivers, "D1")
    assert drivers["D1"]["online"] is False


def test_verify_does_not_affect_other_drivers(drivers):
    verify_driver(drivers, "D1")
    assert drivers["D2"]["verified"] is False
    assert drivers["D2"]["active"] is False


def test_verify_already_verified_driver_is_idempotent(drivers):
    verify_driver(drivers, "D1")
    assert verify_driver(drivers, "D1") == (True, "Driver verified and activated")
    assert drivers["D1"]["verified"] is True


def test_verify_reactivates_suspended_driver(drivers):
    drivers["D1"]["verified"] = True
    drivers["D1"]["active"] = False
    drivers["D1"]["suspension_reason"] = "Fraud"
    verify_driver(drivers, "D1")
    assert drivers["D1"]["active"] is True
    assert drivers["D1"]["suspension_reason"] == "Fraud"


def test_verify_driver_with_empty_record():
    drivers = {"D1": {}}
    verify_driver(drivers, "D1")
    assert drivers["D1"] == {"verified": True, "active": True}


def test_verify_unknown_driver_returns_failure(drivers):
    assert verify_driver(drivers, "X") == (False, "Driver not found")


def test_verify_unknown_driver_does_not_modify(drivers):
    snapshot = {k: dict(v) for k, v in drivers.items()}
    verify_driver(drivers, "X")
    assert drivers == snapshot


def test_verify_empty_drivers():
    assert verify_driver({}, "D1") == (False, "Driver not found")


def test_verify_none_id(drivers):
    assert verify_driver(drivers, None) == (False, "Driver not found")


def test_verify_none_drivers_raises_type_error():
    with pytest.raises(TypeError):
        verify_driver(None, "D1")


def test_verify_unhashable_id_raises_type_error(drivers):
    with pytest.raises(TypeError):
        verify_driver(drivers, ["D1"])
