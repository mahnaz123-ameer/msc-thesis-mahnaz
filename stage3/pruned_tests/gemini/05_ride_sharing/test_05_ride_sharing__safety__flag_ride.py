from safety import flagged_rides, flag_ride
import pytest


def test_flag_ride_normal():
    # Setup
    rides = {}
    ride_id = "ride_123"
    reason = "Driver was speeding"
    flagged_by = "user_456"

    # Execution
    success, message = flag_ride(rides, ride_id, reason, flagged_by)

    # Verification
    assert success is True
    assert message == "Ride flagged for review"
    assert ride_id in rides
    assert rides[ride_id] == {
        "reason": reason,
        "flagged_by": flagged_by,
        "reviewed": False,
    }


def test_flag_ride_empty_ride_id():
    # Setup
    rides = {}
    ride_id = ""
    reason = "Inappropriate behavior"
    flagged_by = "user_789"

    # Execution
    success, message = flag_ride(rides, ride_id, reason, flagged_by)

    # Verification
    assert success is False
    assert message == "Invalid ride ID"
    assert ride_id not in rides
    assert len(rides) == 0


def test_flag_ride_none_ride_id():
    # Setup
    rides = {}
    ride_id = None
    reason = "Vehicle safety concern"
    flagged_by = "driver_123"

    # Execution
    success, message = flag_ride(rides, ride_id, reason, flagged_by)

    # Verification
    assert success is False
    assert message == "Invalid ride ID"
    assert len(rides) == 0


def test_flag_ride_overwrite_existing():
    # Setup
    rides = {
        "ride_999": {
            "reason": "Old reason",
            "flagged_by": "user_111",
            "reviewed": True,
        }
    }
    ride_id = "ride_999"
    new_reason = "New critical safety issue"
    flagged_by = "admin_001"

    # Execution
    success, message = flag_ride(rides, ride_id, new_reason, flagged_by)

    # Verification
    assert success is True
    assert message == "Ride flagged for review"
    assert rides[ride_id]["reason"] == new_reason
    assert rides[ride_id]["flagged_by"] == flagged_by
    # The current implementation resets "reviewed" to False upon re-flagging
    assert rides[ride_id]["reviewed"] is False
