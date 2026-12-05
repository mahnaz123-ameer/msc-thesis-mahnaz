import pytest
from ward import get_occupancy_rate


def test_get_occupancy_rate_normal():
    wards = {"W1": {"total_beds": 10, "occupied_beds": 5}}
    assert get_occupancy_rate(wards, "W1") == 50.0


def test_get_occupancy_rate_rounding():
    wards = {
        "W1": {"total_beds": 3, "occupied_beds": 1},
        "W2": {"total_beds": 3, "occupied_beds": 2},
    }
    assert get_occupancy_rate(wards, "W1") == 33.33
    assert get_occupancy_rate(wards, "W2") == 66.67


def test_get_occupancy_rate_empty_and_full():
    wards = {
        "W1": {"total_beds": 4, "occupied_beds": 0},
        "W2": {"total_beds": 4, "occupied_beds": 4},
    }
    assert get_occupancy_rate(wards, "W1") == 0.0
    assert get_occupancy_rate(wards, "W2") == 100.0


def test_get_occupancy_rate_zero_total_beds():
    wards = {"W1": {"total_beds": 0, "occupied_beds": 0}}
    assert get_occupancy_rate(wards, "W1") == 0.0


def test_get_occupancy_rate_ward_not_found():
    assert get_occupancy_rate({}, "W99") is None
    assert get_occupancy_rate({"W1": {"total_beds": 5, "occupied_beds": 1}}, "W2") is None


def test_get_occupancy_rate_invalid_inputs():
    with pytest.raises(TypeError):
        get_occupancy_rate(None, "W1")
    with pytest.raises(KeyError):
        get_occupancy_rate({"W1": {}}, "W1")
