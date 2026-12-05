import pytest
from driver import verify_driver


def test_verify_driver_success():
    """Test verifying an existing unverified driver."""
    drivers = {
        "d1": {"name": "Alice", "verified": False, "active": False}
    }
    success, message = verify_driver(drivers, "d1")
    
    assert success is True
    assert message == "Driver verified and activated"
    assert drivers["d1"]["verified"] is True
    assert drivers["d1"]["active"] is True


def test_verify_driver_already_verified():
    """Test verifying a driver that is already verified and active."""
    drivers = {
        "d2": {"name": "Bob", "verified": True, "active": True}
    }
    success, message = verify_driver(drivers, "d2")
    
    assert success is True
    assert message == "Driver verified and activated"
    assert drivers["d2"]["verified"] is True
    assert drivers["d2"]["active"] is True


def test_verify_driver_not_found():
    """Test verifying a driver_id that does not exist in the dictionary."""
    drivers = {
        "d1": {"name": "Alice", "verified": False, "active": False}
    }
    success, message = verify_driver(drivers, "non_existent_id")
    
    assert success is False
    assert message == "Driver not found"
    # Ensure original drivers remain unchanged
    assert drivers["d1"]["verified"] is False
    assert drivers["d1"]["active"] is False


def test_verify_driver_empty_dictionary():
    """Test verifying a driver when the drivers dictionary is empty."""
    drivers = {}
    success, message = verify_driver(drivers, "d1")
    
    assert success is False
    assert message == "Driver not found"
    assert drivers == {}
