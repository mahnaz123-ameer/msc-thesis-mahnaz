import pytest
from ride import get_ride_details


def test_get_ride_details_normal():
    """Test retrieving an existing ride from the dictionary."""
    rides = {
        "ride_101": {"origin": "A", "destination": "B", "fare": 15.5},
        "ride_102": {"origin": "C", "destination": "D", "fare": 22.0},
    }
    
    result = get_ride_details(rides, "ride_101")
    assert result == {"origin": "A", "destination": "B", "fare": 15.5}


def test_get_ride_details_non_existent():
    """Test retrieving a ride_id that does not exist in the dictionary."""
    rides = {
        "ride_101": {"origin": "A", "destination": "B", "fare": 15.5}
    }
    
    result = get_ride_details(rides, "ride_999")
    assert result is None


def test_get_ride_details_empty_dictionary():
    """Test retrieving a ride from an empty rides dictionary."""
    rides = {}
    
    result = get_ride_details(rides, "ride_101")
    assert result is None


def test_get_ride_details_none_ride_id():
    """Test passing None as the ride_id."""
    rides = {
        "ride_101": {"origin": "A", "destination": "B", "fare": 15.5},
        None: {"origin": "Unknown", "destination": "Unknown", "fare": 0.0}
    }
    
    # Can handle dictionary keys that are explicitly None if present
    assert get_ride_details(rides, None) == {"origin": "Unknown", "destination": "Unknown", "fare": 0.0}
    
    # Or return None if not present
    clean_rides = {"ride_101": {"origin": "A", "destination": "B", "fare": 15.5}}
    assert get_ride_details(clean_rides, None) is None


def test_get_ride_details_invalid_rides_type():
    """Test that passing a non-dictionary object without a .get method raises an AttributeError."""
    with pytest.raises(AttributeError):
        get_ride_details(["ride_101", "ride_102"], "ride_101")
