import pytest
from doctor import get_all_active_doctors


def test_mixed_active_and_inactive_doctors():
    doctors = {
        "D1": {"name": "Dr. Alice", "active": True},
        "D2": {"name": "Dr. Bob", "active": False},
        "D3": {"name": "Dr. Carol", "active": True},
    }
    result = get_all_active_doctors(doctors)
    assert result == {
        "D1": {"name": "Dr. Alice", "active": True},
        "D3": {"name": "Dr. Carol", "active": True},
    }


def test_all_doctors_active():
    doctors = {
        "D1": {"name": "Dr. Alice", "active": True},
        "D2": {"name": "Dr. Bob", "active": True},
    }
    assert get_all_active_doctors(doctors) == doctors


def test_all_doctors_inactive():
    doctors = {
        "D1": {"name": "Dr. Alice", "active": False},
        "D2": {"name": "Dr. Bob", "active": False},
    }
    assert get_all_active_doctors(doctors) == {}


def test_empty_doctors_dict():
    assert get_all_active_doctors({}) == {}


def test_does_not_mutate_input():
    doctors = {
        "D1": {"name": "Dr. Alice", "active": True},
        "D2": {"name": "Dr. Bob", "active": False},
    }
    snapshot = dict(doctors)
    result = get_all_active_doctors(doctors)
    assert doctors == snapshot
    assert result is not doctors


def test_invalid_doctors_none_raises():
    with pytest.raises(AttributeError):
        get_all_active_doctors(None)


def test_missing_active_key_raises():
    doctors = {"D1": {"name": "Dr. Alice"}}
    with pytest.raises(KeyError):
        get_all_active_doctors(doctors)
