import pytest
from ride import get_ride_details


@pytest.fixture
def rides():
    return {
        "R1": {"rider_id": "U1", "driver_id": "D1", "status": "completed", "fare": 150},
        "R2": {"rider_id": "U2", "driver_id": None, "status": "requested", "fare": 0},
    }


def test_get_existing_ride_returns_details(rides):
    assert get_ride_details(rides, "R1") == {
        "rider_id": "U1", "driver_id": "D1", "status": "completed", "fare": 150,
    }


def test_get_ride_returns_same_object(rides):
    assert get_ride_details(rides, "R2") is rides["R2"]


def test_get_ride_does_not_modify_rides(rides):
    snapshot = {k: dict(v) for k, v in rides.items()}
    get_ride_details(rides, "R1")
    assert rides == snapshot


def test_get_unknown_ride_returns_none(rides):
    assert get_ride_details(rides, "R999") is None


def test_get_ride_from_empty_dict_returns_none():
    assert get_ride_details({}, "R1") is None


def test_get_ride_none_id_returns_none(rides):
    assert get_ride_details(rides, None) is None


def test_get_ride_with_empty_details():
    assert get_ride_details({"R1": {}}, "R1") == {}


def test_get_ride_with_none_value_stored():
    assert get_ride_details({"R1": None}, "R1") is None


def test_get_ride_integer_id():
    assert get_ride_details({1: {"status": "requested"}}, 1) == {"status": "requested"}


def test_get_ride_id_type_mismatch_returns_none():
    assert get_ride_details({1: {"status": "requested"}}, "1") is None


def test_get_ride_none_rides_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_ride_details(None, "R1")


def test_get_ride_list_rides_raises_attribute_error():
    with pytest.raises(AttributeError):
        get_ride_details([], "R1")


def test_get_ride_unhashable_id_raises_type_error(rides):
    with pytest.raises(TypeError):
        get_ride_details(rides, ["R1"])
