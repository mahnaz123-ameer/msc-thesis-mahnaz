import pytest
from safety import stop_trip_sharing


@pytest.fixture
def trips():
    return {
        "R1": {"shared_with": ["+8801700000000"], "active": True},
        "R2": {"shared_with": ["+8801800000000"], "active": True},
    }


def test_stop_sharing_returns_success(trips):
    assert stop_trip_sharing(trips, "R1") == (True, "Trip sharing stopped")


def test_stop_sharing_sets_active_false(trips):
    stop_trip_sharing(trips, "R1")
    assert trips["R1"]["active"] is False


def test_stop_sharing_keeps_entry_and_other_fields(trips):
    stop_trip_sharing(trips, "R1")
    assert "R1" in trips
    assert trips["R1"]["shared_with"] == ["+8801700000000"]


def test_stop_sharing_does_not_affect_other_trips(trips):
    stop_trip_sharing(trips, "R1")
    assert trips["R2"]["active"] is True


def test_stop_sharing_already_stopped(trips):
    stop_trip_sharing(trips, "R1")
    assert stop_trip_sharing(trips, "R1") == (True, "Trip sharing stopped")
    assert trips["R1"]["active"] is False


def test_stop_sharing_empty_record():
    trips = {"R1": {}}
    stop_trip_sharing(trips, "R1")
    assert trips["R1"] == {"active": False}


def test_stop_sharing_unknown_ride_returns_failure(trips):
    assert stop_trip_sharing(trips, "X") == (False, "No active trip sharing")


def test_stop_sharing_unknown_ride_does_not_modify(trips):
    snapshot = {k: dict(v) for k, v in trips.items()}
    stop_trip_sharing(trips, "X")
    assert trips == snapshot


def test_stop_sharing_empty_dict():
    assert stop_trip_sharing({}, "R1") == (False, "No active trip sharing")


def test_stop_sharing_none_ride_id(trips):
    assert stop_trip_sharing(trips, None) == (False, "No active trip sharing")


def test_stop_sharing_none_container_raises_type_error():
    with pytest.raises(TypeError):
        stop_trip_sharing(None, "R1")


def test_stop_sharing_unhashable_id_raises_type_error(trips):
    with pytest.raises(TypeError):
        stop_trip_sharing(trips, ["R1"])
