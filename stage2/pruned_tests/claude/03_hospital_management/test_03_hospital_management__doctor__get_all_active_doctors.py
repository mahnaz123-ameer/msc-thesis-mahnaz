import pytest
from doctor import get_all_active_doctors


def make_doctors():
    return {
        "D1": {"name": "A", "active": True},
        "D2": {"name": "B", "active": False},
        "D3": {"name": "C", "active": True},
    }


def test_returns_only_active():
    assert set(get_all_active_doctors(make_doctors())) == {"D1", "D3"}


def test_all_inactive_returns_empty():
    doctors = {"D1": {"active": False}, "D2": {"active": False}}
    assert get_all_active_doctors(doctors) == {}


def test_all_active_returns_all():
    doctors = {"D1": {"active": True}, "D2": {"active": True}}
    assert get_all_active_doctors(doctors) == doctors


def test_empty_input():
    assert get_all_active_doctors({}) == {}


def test_values_are_same_objects():
    doctors = make_doctors()
    assert get_all_active_doctors(doctors)["D1"] is doctors["D1"]


def test_returns_new_dict():
    doctors = make_doctors()
    result = get_all_active_doctors(doctors)
    result.clear()
    assert len(doctors) == 3


def test_truthy_falsy_active_values():
    doctors = {"D1": {"active": 1}, "D2": {"active": 0}, "D3": {"active": None}, "D4": {"active": "yes"}}
    assert set(get_all_active_doctors(doctors)) == {"D1", "D4"}


def test_missing_active_key_raises():
    with pytest.raises(KeyError):
        get_all_active_doctors({"D1": {"name": "A"}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_all_active_doctors(None)
