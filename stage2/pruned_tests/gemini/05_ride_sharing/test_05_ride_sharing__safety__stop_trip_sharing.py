import pytest
from safety import stop_trip_sharing


def test_stop_trip_sharing_success():
    trips_shared = {
        "ride_123": {"active": True, "destination": "Downtown"}
    }
    success, message = stop_trip_sharing(trips_shared, "ride_123")
    
    assert success is True
    assert message == "Trip sharing stopped"
    assert trips_shared["ride_123"]["active"] is False


def test_stop_trip_sharing_not_found():
    trips_shared = {
        "ride_123": {"active": True, "destination": "Downtown"}
    }
    success, message = stop_trip_sharing(trips_shared, "ride_999")
    
    assert success is False
    assert message == "No active trip sharing"


def test_stop_trip_sharing_empty_dict():
    trips_shared = {}
    success, message = stop_trip_sharing(trips_shared, "ride_123")
    
    assert success is False
    assert message == "No active trip sharing"


def test_stop_trip_sharing_already_inactive():
    trips_shared = {
        "ride_123": {"active": False, "destination": "Downtown"}
    }
    success, message = stop_trip_sharing(trips_shared, "ride_123")
    
    # Depending on implementation, it might still return True and set it to False
    assert success is True
    assert message == "Trip sharing stopped"
    assert trips_shared["ride_123"]["active"] is False


def test_stop_trip_sharing_none_ride_id():
    trips_shared = {
        "ride_123": {"active": True}
    }
    success, message = stop_trip_sharing(trips_shared, None)
    
    assert success is False
    assert message == "No active trip sharing"
