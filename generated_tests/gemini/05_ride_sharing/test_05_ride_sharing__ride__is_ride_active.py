import pytest
from ride import is_ride_active


def test_ride_active_requested():
    rides = {
        "ride_1": {"status": "requested"}
    }
    assert is_ride_active(rides, "ride_1") is True


def test_ride_active_accepted():
    rides = {
        "ride_2": {"status": "accepted"}
    }
    assert is_ride_active(rides, "ride_2") is True


def test_ride_active_in_progress():
    rides = {
        "ride_3": {"status": "in_progress"}
    }
    assert is_ride_active(rides, "ride_3") is True


def test_ride_not_active_completed():
    rides = {
        "ride_4": {"status": "completed"}
    }
    assert is_ride_active(rides, "ride_4") is False


def test_ride_not_active_cancelled():
    rides = {
        "ride_5": {"status": "cancelled"}
    }
    assert is_ride_active(rides, "ride_5") is False


def test_ride_id_not_found():
    rides = {
        "ride_1": {"status": "in_progress"}
    }
    assert is_ride_active(rides, "non_existent_ride") is False


def test_empty_rides_dictionary():
    rides = {}
    assert is_ride_active(rides, "ride_1") is False


def test_unknown_status_string():
    rides = {
        "ride_6": {"status": "unknown_status"}
    }
    assert is_ride_active(rides, "ride_6") is False
