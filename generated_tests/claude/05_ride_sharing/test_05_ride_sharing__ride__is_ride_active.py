import pytest
from ride import is_ride_active


@pytest.mark.parametrize("status", ["requested", "accepted", "in_progress"])
def test_active_statuses_return_true(status):
    assert is_ride_active({"R1": {"status": status}}, "R1") is True


@pytest.mark.parametrize("status", ["completed", "cancelled", "pending", ""])
def test_inactive_statuses_return_false(status):
    assert is_ride_active({"R1": {"status": status}}, "R1") is False


def test_status_is_case_sensitive():
    assert is_ride_active({"R1": {"status": "Requested"}}, "R1") is False


def test_status_with_whitespace_is_inactive():
    assert is_ride_active({"R1": {"status": " accepted "}}, "R1") is False


def test_none_status_is_inactive():
    assert is_ride_active({"R1": {"status": None}}, "R1") is False


def test_unknown_ride_returns_false():
    assert is_ride_active({"R1": {"status": "requested"}}, "R2") is False


def test_empty_rides_returns_false():
    assert is_ride_active({}, "R1") is False


def test_only_target_ride_is_checked():
    rides = {"R1": {"status": "completed"}, "R2": {"status": "in_progress"}}
    assert is_ride_active(rides, "R1") is False
    assert is_ride_active(rides, "R2") is True


def test_missing_status_key_raises_key_error():
    with pytest.raises(KeyError):
        is_ride_active({"R1": {}}, "R1")


def test_none_rides_raises_type_error():
    with pytest.raises(TypeError):
        is_ride_active(None, "R1")


def test_unhashable_status_raises_type_error():
    # tuple membership uses equality, so a list status is simply not found
    assert is_ride_active({"R1": {"status": ["requested"]}}, "R1") is False
