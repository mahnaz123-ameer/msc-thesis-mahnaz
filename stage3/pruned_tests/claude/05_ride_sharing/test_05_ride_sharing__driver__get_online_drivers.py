import pytest
from driver import get_online_drivers


def test_returns_online_only():
    drivers = {"D1": {"online": True}, "D2": {"online": False}, "D3": {"online": True}}
    assert set(get_online_drivers(drivers)) == {"D1", "D3"}


def test_none_online():
    assert get_online_drivers({"D1": {"online": False}}) == {}


def test_all_online():
    drivers = {"D1": {"online": True}, "D2": {"online": True}}
    assert get_online_drivers(drivers) == drivers


def test_empty():
    assert get_online_drivers({}) == {}


def test_returns_new_dict():
    drivers = {"D1": {"online": True}}
    assert get_online_drivers(drivers) is not drivers


def test_records_preserved():
    rec = {"online": True, "name": "Ann"}
    assert get_online_drivers({"D1": rec})["D1"] is rec


def test_truthiness():
    drivers = {"D1": {"online": 0}, "D2": {"online": "yes"}, "D3": {"online": None}}
    assert set(get_online_drivers(drivers)) == {"D2"}


def test_missing_online_key_raises():
    with pytest.raises(KeyError):
        get_online_drivers({"D1": {}})


def test_none_input_raises():
    with pytest.raises(AttributeError):
        get_online_drivers(None)
