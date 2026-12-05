import pytest
from driver import suspend_driver


def test_suspend_driver_success():
    drivers = {
        "d123": {
            "active": True,
            "online": True,
            "suspension_reason": None,
        }
    }
    success, message = suspend_driver(drivers, "d123", "Policy violation")
    
    assert success is True
    assert message == "Driver suspended"
    assert drivers["d123"]["active"] is False
    assert drivers["d123"]["online"] is False
    assert drivers["d123"]["suspension_reason"] == "Policy violation"


def test_suspend_driver_already_inactive():
    drivers = {
        "d456": {
            "active": False,
            "online": False,
            "suspension_reason": "Previous offense",
        }
    }
    success, message = suspend_driver(drivers, "d456", "New violation")
    
    assert success is True
    assert message == "Driver suspended"
    assert drivers["d456"]["active"] is False
    assert drivers["d456"]["online"] is False
    assert drivers["d456"]["suspension_reason"] == "New violation"


def test_suspend_driver_not_found():
    drivers = {
        "d123": {
            "active": True,
            "online": True,
            "suspension_reason": None,
        }
    }
    success, message = suspend_driver(drivers, "nonexistent_id", "Fraud")
    
    assert success is False
    assert message == "Driver not found"
    # Ensure original dictionary was not mutated
    assert drivers["d123"]["active"] is True
    assert drivers["d123"]["online"] is True


def test_suspend_driver_empty_drivers_dict():
    drivers = {}
    success, message = suspend_driver(drivers, "d123", "No reason")
    
    assert success is False
    assert message == "Driver not found"
    assert drivers == {}


def test_suspend_driver_empty_reason():
    drivers = {
        "d789": {
            "active": True,
            "online": True,
            "suspension_reason": None,
        }
    }
    success, message = suspend_driver(drivers, "d789", "")
    
    assert success is True
    assert message == "Driver suspended"
    assert drivers["d789"]["active"] is False
    assert drivers["d789"]["online"] is False
    assert drivers["d789"]["suspension_reason"] == ""
