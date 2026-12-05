import pytest
from rider import deactivate_rider


def test_deactivate_rider_success():
    """Test successfully deactivating an active rider."""
    riders = {
        "r1": {"name": "Alice", "active": True}
    }
    
    success, message = deactivate_rider(riders, "r1")
    
    assert success is True
    assert message == "Rider deactivated"
    assert riders["r1"]["active"] is False


def test_deactivate_rider_already_inactive():
    """Test deactivating a rider who is already inactive."""
    riders = {
        "r2": {"name": "Bob", "active": False}
    }
    
    success, message = deactivate_rider(riders, "r2")
    
    assert success is True
    assert message == "Rider deactivated"
    assert riders["r2"]["active"] is False


def test_deactivate_rider_not_found():
    """Test attempting to deactivate a rider ID that does not exist."""
    riders = {
        "r1": {"name": "Alice", "active": True}
    }
    
    success, message = deactivate_rider(riders, "non_existent_id")
    
    assert success is False
    assert message == "Rider not found"


def test_deactivate_rider_empty_dictionary():
    """Test attempting to deactivate a rider when the riders dictionary is empty."""
    riders = {}
    
    success, message = deactivate_rider(riders, "r1")
    
    assert success is False
    assert message == "Rider not found"


def test_deactivate_rider_none_id():
    """Test passing None as the rider_id."""
    riders = {
        "r1": {"name": "Alice", "active": True}
    }
    
    success, message = deactivate_rider(riders, None)
    
    assert success is False
    assert message == "Rider not found"
