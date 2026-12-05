import pytest
from ward import get_occupancy_rate


def test_half_occupied():
    wards = {"W1": {"total_beds": 10, "occupied_beds": 5}}
    assert get_occupancy_rate(wards, "W1") == 50.0


def test_full():
    assert get_occupancy_rate({"W1": {"total_beds": 4, "occupied_beds": 4}}, "W1") == 100.0


def test_empty_ward():
    assert get_occupancy_rate({"W1": {"total_beds": 4, "occupied_beds": 0}}, "W1") == 0.0


def test_rounding_two_decimals():
    assert get_occupancy_rate({"W1": {"total_beds": 3, "occupied_beds": 1}}, "W1") == 33.33


def test_rounding_up():
    assert get_occupancy_rate({"W1": {"total_beds": 3, "occupied_beds": 2}}, "W1") == 66.67


def test_zero_total_beds():
    result = get_occupancy_rate({"W1": {"total_beds": 0, "occupied_beds": 0}}, "W1")
    assert result == 0.0
    assert isinstance(result, float)


def test_ward_not_found_returns_none():
    assert get_occupancy_rate({"W1": {"total_beds": 1, "occupied_beds": 0}}, "W2") is None


def test_empty_wards_returns_none():
    assert get_occupancy_rate({}, "W1") is None


def test_over_capacity():
    assert get_occupancy_rate({"W1": {"total_beds": 2, "occupied_beds": 3}}, "W1") == 150.0


def test_returns_float():
    assert isinstance(get_occupancy_rate({"W1": {"total_beds": 10, "occupied_beds": 5}}, "W1"), float)


def test_missing_key_raises():
    with pytest.raises(KeyError):
        get_occupancy_rate({"W1": {"occupied_beds": 1}}, "W1")


def test_none_wards_raises():
    with pytest.raises(TypeError):
        get_occupancy_rate(None, "W1")


def test_string_beds_raises():
    with pytest.raises(TypeError):
        get_occupancy_rate({"W1": {"total_beds": "10", "occupied_beds": 5}}, "W1")
