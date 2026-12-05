import pytest
from driver import go_offline

def test_go_offline_success():
    """Test setting an existing online driver to offline."""
    drivers = {
        "d1": {"online": True, "name": "Alice"}
    }
    success, message = go_offline(drivers, "d1")
    
    assert success is True
    assert message == "Driver is now offline"
    assert drivers["d1"]["online"] is False

def test_go_offline_already_offline():
    """Test setting an existing offline driver to offline (idempotency)."""
    drivers = {
        "d2": {"online": False, "name": "Bob"}
    }
    success, message = go_offline(drivers, "d2")
    
    assert success is True
    assert message == "Driver is now offline"
    assert drivers["d2"]["online"] is False

def test_go_offline_driver_not_found():
    """Test attempting to set a non-existent driver to offline."""
    drivers = {
        "d1": {"online": True, "name": "Alice"}
    }
    success, message = go_offline(drivers, "non_existent_id")
    
    assert success is False
    assert message == "Driver not found"

def test_go_offline_empty_drivers_dict():
    """Test with an empty drivers dictionary."""
    drivers = {}
    success, message = go_offline(drivers, "d1")
    
    assert success is False
    assert message == "Driver not found"

def test_go_offline_invalid_driver_id_type():
    """Test with a driver_id of an invalid type (e.g., integer instead of string)."""
    drivers = {
        "d1": {"online": True, "name": "Alice"}
    }
    # Assuming driver_ids are strings, passing an int should not be found
    success, message = go_offline(drivers, 1)
    
    assert success is False
    assert message == "Driver not found"
