import pytest
from rider import increment_ride_count


@pytest.fixture
def riders():
    return {
        "U1": {"name": "Alice", "total_rides": 0},
        "U2": {"name": "Bob", "total_rides": 7},
    }


def test_increment_returns_success(riders):
    assert increment_ride_count(riders, "U1") == (True, "Ride count updated")


def test_increment_from_zero(riders):
    increment_ride_count(riders, "U1")
    assert riders["U1"]["total_rides"] == 1


def test_increment_from_existing_count(riders):
    increment_ride_count(riders, "U2")
    assert riders["U2"]["total_rides"] == 8


def test_increment_multiple_times(riders):
    for _ in range(5):
        increment_ride_count(riders, "U1")
    assert riders["U1"]["total_rides"] == 5


def test_increment_does_not_affect_other_riders(riders):
    increment_ride_count(riders, "U1")
    assert riders["U2"]["total_rides"] == 7


def test_increment_keeps_other_fields(riders):
    increment_ride_count(riders, "U1")
    assert riders["U1"]["name"] == "Alice"


def test_increment_float_count():
    riders = {"U1": {"total_rides": 1.5}}
    increment_ride_count(riders, "U1")
    assert riders["U1"]["total_rides"] == 2.5


def test_increment_unknown_rider_returns_failure(riders):
    assert increment_ride_count(riders, "X") == (False, "Rider not found")


def test_increment_unknown_rider_does_not_modify(riders):
    snapshot = {k: dict(v) for k, v in riders.items()}
    increment_ride_count(riders, "X")
    assert riders == snapshot


def test_increment_empty_riders():
    assert increment_ride_count({}, "U1") == (False, "Rider not found")


def test_increment_missing_total_rides_raises_key_error():
    with pytest.raises(KeyError):
        increment_ride_count({"U1": {}}, "U1")


def test_increment_none_total_rides_raises_type_error():
    with pytest.raises(TypeError):
        increment_ride_count({"U1": {"total_rides": None}}, "U1")


def test_increment_none_riders_raises_type_error():
    with pytest.raises(TypeError):
        increment_ride_count(None, "U1")
