import pytest
from ward import get_all_available_wards


def test_get_all_available_wards_mixed():
    wards = {
        "W1": {"total_beds": 10, "occupied_beds": 4, "active": True},
        "W2": {"total_beds": 5, "occupied_beds": 5, "active": True},
        "W3": {"total_beds": 8, "occupied_beds": 0, "active": False},
        "W4": {"total_beds": 1, "occupied_beds": 0, "active": True},
    }
    result = get_all_available_wards(wards)
    assert set(result.keys()) == {"W1", "W4"}


def test_get_all_available_wards_all_full():
    wards = {
        "W1": {"total_beds": 2, "occupied_beds": 2, "active": True},
        "W2": {"total_beds": 3, "occupied_beds": 4, "active": True},
    }
    assert get_all_available_wards(wards) == {}


def test_get_all_available_wards_all_inactive():
    wards = {"W1": {"total_beds": 5, "occupied_beds": 0, "active": False}}
    assert get_all_available_wards(wards) == {}


def test_get_all_available_wards_empty():
    assert get_all_available_wards({}) == {}


def test_get_all_available_wards_invalid_inputs():
    with pytest.raises(AttributeError):
        get_all_available_wards(None)
    with pytest.raises(KeyError):
        get_all_available_wards({"W1": {"active": True}})
